-- Story 1.2 — DOWN Étape 3/3
-- Rollback de 20260601_040000_buildings_acp_id_not_null.sql.
--
-- Démarche :
--   1. Ré-ajoute organization_id NULLABLE (le NOT NULL viendra après backfill
--      inverse — on copie depuis acps.organization_id).
--   2. Backfill : building.organization_id = (SELECT organization_id FROM
--      acps WHERE id = building.acp_id).
--   3. Restore les trois index qui portaient organization_id : DROP COLUMN les
--      avait tous emportés.
--   4. ALTER acp_id DROP NOT NULL (acp_id redevient NULLABLE pour permettre
--      l'enchaînement avec le DOWN 030000 qui nullify acp_id).
--
-- La policy buildings_isolation n'est PAS recréée : 20250103000002 l'avait
-- retirée avec toutes les autres. La rendre donnait un schéma qui n'a jamais
-- existé (vu par harness/migrations.sh).

ALTER TABLE buildings ADD COLUMN organization_id UUID NULL REFERENCES organizations(id) ON DELETE CASCADE;

UPDATE buildings b
SET organization_id = (
    SELECT a.organization_id FROM acps a WHERE a.id = b.acp_id
)
WHERE b.acp_id IS NOT NULL;

-- Restore les index (création conditionnelle pour idempotence).
CREATE INDEX IF NOT EXISTS idx_buildings_organization_id
    ON buildings(organization_id);
CREATE INDEX IF NOT EXISTS idx_buildings_org_name
    ON buildings(organization_id, name);
CREATE INDEX IF NOT EXISTS idx_buildings_org_created
    ON buildings(organization_id, created_at DESC);

ALTER TABLE buildings ALTER COLUMN acp_id DROP NOT NULL;
