use crate::application::dto::{BuildingFilters, PageRequest};
use crate::application::ports::BuildingRepository;
use crate::domain::entities::{Building, BuildingMetrics};
use crate::infrastructure::database::pool::DbPool;
use async_trait::async_trait;
use rust_decimal::Decimal;
use sqlx::Row;
use uuid::Uuid;

pub struct PostgresBuildingRepository {
    pool: DbPool,
}

impl PostgresBuildingRepository {
    pub fn new(pool: DbPool) -> Self {
        Self { pool }
    }

    /// L'adresse publique de l'immeuble, distinguée si elle est déjà prise.
    ///
    /// Le slug est unique sur toute la base et ne porte que le nom et la
    /// ville : sans ce suffixe, deux copropriétés bruxelloises ne pouvaient
    /// pas avoir chacune leur « Bloc A ».
    async fn slug_libre(&self, building: &Building) -> Result<Option<String>, String> {
        let Some(slug) = &building.slug else {
            return Ok(None);
        };
        let pris: bool = sqlx::query_scalar(
            "SELECT EXISTS (SELECT 1 FROM buildings WHERE slug = $1 AND id <> $2)",
        )
        .bind(slug)
        .bind(building.id)
        .fetch_one(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(Some(if pris {
            format!("{slug}-{}", building.id.simple())
        } else {
            slug.clone()
        }))
    }
}

#[async_trait]
impl BuildingRepository for PostgresBuildingRepository {
    async fn create(&self, building: &Building) -> Result<Building, String> {
        let slug = self.slug_libre(building).await?;
        sqlx::query(
            r#"
            INSERT INTO buildings (id, acp_id, name, address, city, postal_code, country, total_units, total_tantiemes, construction_year, syndic_name, syndic_email, syndic_phone, syndic_address, syndic_office_hours, syndic_emergency_contact, slug, created_at, updated_at)
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14, $15, $16, $17, $18, $19)
            "#,
        )
        .bind(building.id)
        .bind(building.acp_id)
        .bind(&building.name)
        .bind(&building.address)
        .bind(&building.city)
        .bind(&building.postal_code)
        .bind(&building.country)
        .bind(building.total_units)
        .bind(building.total_tantiemes)
        .bind(building.construction_year)
        .bind(&building.syndic_name)
        .bind(&building.syndic_email)
        .bind(&building.syndic_phone)
        .bind(&building.syndic_address)
        .bind(&building.syndic_office_hours)
        .bind(&building.syndic_emergency_contact)
        .bind(&slug)
        .bind(building.created_at)
        .bind(building.updated_at)
        .execute(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(Building {
            slug,
            ..building.clone()
        })
    }

    async fn find_by_id(&self, id: Uuid) -> Result<Option<Building>, String> {
        let row = sqlx::query(
            r#"
            SELECT id, acp_id, name, address, city, postal_code, country, total_units, total_tantiemes, construction_year, syndic_name, syndic_email, syndic_phone, syndic_address, syndic_office_hours, syndic_emergency_contact, slug, created_at, updated_at
            FROM buildings
            WHERE id = $1
            "#,
        )
        .bind(id)
        .fetch_optional(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(row.map(|row| Building {
            id: row.get("id"),
            acp_id: row.get("acp_id"),
            name: row.get("name"),
            address: row.get("address"),
            city: row.get("city"),
            postal_code: row.get("postal_code"),
            country: row.get("country"),
            total_units: row.get("total_units"),
            total_tantiemes: row.get("total_tantiemes"),
            construction_year: row.get("construction_year"),
            syndic_name: row.get("syndic_name"),
            syndic_email: row.get("syndic_email"),
            syndic_phone: row.get("syndic_phone"),
            syndic_address: row.get("syndic_address"),
            syndic_office_hours: row.get("syndic_office_hours"),
            syndic_emergency_contact: row.get("syndic_emergency_contact"),
            slug: row.get("slug"),
            created_at: row.get("created_at"),
            updated_at: row.get("updated_at"),
        }))
    }

    async fn find_all(&self) -> Result<Vec<Building>, String> {
        let rows = sqlx::query(
            r#"
            SELECT id, acp_id, name, address, city, postal_code, country, total_units, total_tantiemes, construction_year, syndic_name, syndic_email, syndic_phone, syndic_address, syndic_office_hours, syndic_emergency_contact, slug, created_at, updated_at
            FROM buildings
            ORDER BY created_at DESC
            "#,
        )
        .fetch_all(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(rows
            .iter()
            .map(|row| Building {
                id: row.get("id"),
                acp_id: row.get("acp_id"),
                name: row.get("name"),
                address: row.get("address"),
                city: row.get("city"),
                postal_code: row.get("postal_code"),
                country: row.get("country"),
                total_units: row.get("total_units"),
                total_tantiemes: row.get("total_tantiemes"),
                construction_year: row.get("construction_year"),
                syndic_name: row.get("syndic_name"),
                syndic_email: row.get("syndic_email"),
                syndic_phone: row.get("syndic_phone"),
                syndic_address: row.get("syndic_address"),
                syndic_office_hours: row.get("syndic_office_hours"),
                syndic_emergency_contact: row.get("syndic_emergency_contact"),
                slug: row.get("slug"),
                created_at: row.get("created_at"),
                updated_at: row.get("updated_at"),
            })
            .collect())
    }

    async fn find_all_paginated(
        &self,
        page_request: &PageRequest,
        filters: &BuildingFilters,
    ) -> Result<(Vec<Building>, i64), String> {
        // Validate page request
        page_request.validate()?;

        // Build WHERE clause dynamically
        let mut where_clauses = Vec::new();
        let mut param_count = 0;

        // Story 1.2/1.3 — scope filter on `acp_id` direct or via parent
        // organization (resolved by use_case `list_for_acp` / `list_for_scope`).
        if filters.organization_id.is_some() {
            param_count += 1;
            // Filter by org via the parent ACP's organization_id (since
            // buildings.organization_id was DROPped in migration 040000).
            where_clauses.push(format!(
                "acp_id IN (SELECT id FROM acps WHERE organization_id = ${})",
                param_count
            ));
        }

        if filters.acp_id.is_some() {
            param_count += 1;
            where_clauses.push(format!("acp_id = ${}", param_count));
        }

        if filters.city.is_some() {
            param_count += 1;
            where_clauses.push(format!("city ILIKE ${}", param_count));
        }

        if filters.construction_year.is_some() {
            param_count += 1;
            where_clauses.push(format!("construction_year = ${}", param_count));
        }

        if filters.min_units.is_some() {
            param_count += 1;
            where_clauses.push(format!("total_units >= ${}", param_count));
        }

        if filters.max_units.is_some() {
            param_count += 1;
            where_clauses.push(format!("total_units <= ${}", param_count));
        }

        // BUG-WF14-2: Filtrer par owner — ne montrer que les buildings où le user possède un lot
        if filters.owner_user_id.is_some() {
            param_count += 1;
            where_clauses.push(format!(
                "id IN (SELECT DISTINCT u.building_id FROM units u \
                 INNER JOIN unit_owners uo ON uo.unit_id = u.id \
                 INNER JOIN owners o ON o.id = uo.owner_id \
                 WHERE o.user_id = ${} AND uo.end_date IS NULL)",
                param_count
            ));
        }

        if filters.search.is_some() {
            param_count += 1;
            where_clauses.push(format!(
                "(name ILIKE ${p} OR city ILIKE ${p} OR address ILIKE ${p})",
                p = param_count
            ));
        }

        let where_clause = if where_clauses.is_empty() {
            String::new()
        } else {
            format!("WHERE {}", where_clauses.join(" AND "))
        };

        // Validate sort column (whitelist)
        let allowed_columns = [
            "name",
            "created_at",
            "total_units",
            "city",
            "construction_year",
        ];
        let sort_column = page_request.sort_by.as_deref().unwrap_or("created_at");

        if !allowed_columns.contains(&sort_column) {
            return Err(format!("Invalid sort column: {}", sort_column));
        }

        // Count total items
        let count_query = format!("SELECT COUNT(*) FROM buildings {}", where_clause);
        let mut count_query = sqlx::query_scalar::<_, i64>(&count_query);

        if let Some(org_id) = filters.organization_id {
            count_query = count_query.bind(org_id);
        }
        if let Some(acp_id) = filters.acp_id {
            count_query = count_query.bind(acp_id);
        }
        if let Some(city) = &filters.city {
            count_query = count_query.bind(format!("%{}%", city));
        }
        if let Some(year) = filters.construction_year {
            count_query = count_query.bind(year);
        }
        if let Some(min) = filters.min_units {
            count_query = count_query.bind(min);
        }
        if let Some(max) = filters.max_units {
            count_query = count_query.bind(max);
        }
        if let Some(owner_id) = filters.owner_user_id {
            count_query = count_query.bind(owner_id);
        }
        if let Some(search) = &filters.search {
            count_query = count_query.bind(format!("%{}%", search));
        }

        let total_items = count_query
            .fetch_one(&self.pool)
            .await
            .map_err(|e| format!("Database error: {}", e))?;

        // Fetch paginated data
        param_count += 1;
        let limit_param = param_count;
        param_count += 1;
        let offset_param = param_count;

        let data_query = format!(
            "SELECT id, acp_id, name, address, city, postal_code, country, total_units, total_tantiemes, construction_year, syndic_name, syndic_email, syndic_phone, syndic_address, syndic_office_hours, syndic_emergency_contact, slug, created_at, updated_at \
             FROM buildings {} ORDER BY {} {} LIMIT ${} OFFSET ${}",
            where_clause,
            sort_column,
            page_request.order.to_sql(),
            limit_param,
            offset_param
        );

        let mut data_query = sqlx::query(&data_query);

        if let Some(org_id) = filters.organization_id {
            data_query = data_query.bind(org_id);
        }
        if let Some(acp_id) = filters.acp_id {
            data_query = data_query.bind(acp_id);
        }
        if let Some(city) = &filters.city {
            data_query = data_query.bind(format!("%{}%", city));
        }
        if let Some(year) = filters.construction_year {
            data_query = data_query.bind(year);
        }
        if let Some(min) = filters.min_units {
            data_query = data_query.bind(min);
        }
        if let Some(max) = filters.max_units {
            data_query = data_query.bind(max);
        }
        if let Some(owner_id) = filters.owner_user_id {
            data_query = data_query.bind(owner_id);
        }
        if let Some(search) = &filters.search {
            data_query = data_query.bind(format!("%{}%", search));
        }

        data_query = data_query
            .bind(page_request.limit())
            .bind(page_request.offset());

        let rows = data_query
            .fetch_all(&self.pool)
            .await
            .map_err(|e| format!("Database error: {}", e))?;

        let buildings: Vec<Building> = rows
            .iter()
            .map(|row| Building {
                id: row.get("id"),
                acp_id: row.get("acp_id"),
                name: row.get("name"),
                address: row.get("address"),
                city: row.get("city"),
                postal_code: row.get("postal_code"),
                country: row.get("country"),
                total_units: row.get("total_units"),
                total_tantiemes: row.get("total_tantiemes"),
                construction_year: row.get("construction_year"),
                syndic_name: row.get("syndic_name"),
                syndic_email: row.get("syndic_email"),
                syndic_phone: row.get("syndic_phone"),
                syndic_address: row.get("syndic_address"),
                syndic_office_hours: row.get("syndic_office_hours"),
                syndic_emergency_contact: row.get("syndic_emergency_contact"),
                slug: row.get("slug"),
                created_at: row.get("created_at"),
                updated_at: row.get("updated_at"),
            })
            .collect();

        Ok((buildings, total_items))
    }

    async fn update(&self, building: &Building) -> Result<Building, String> {
        let slug = self.slug_libre(building).await?;
        sqlx::query(
            r#"
            UPDATE buildings
            SET acp_id = $2, name = $3, address = $4, city = $5, postal_code = $6, country = $7, total_units = $8, total_tantiemes = $9, construction_year = $10, syndic_name = $11, syndic_email = $12, syndic_phone = $13, syndic_address = $14, syndic_office_hours = $15, syndic_emergency_contact = $16, slug = $17, updated_at = $18
            WHERE id = $1
            "#,
        )
        .bind(building.id)
        .bind(building.acp_id)
        .bind(&building.name)
        .bind(&building.address)
        .bind(&building.city)
        .bind(&building.postal_code)
        .bind(&building.country)
        .bind(building.total_units)
        .bind(building.total_tantiemes)
        .bind(building.construction_year)
        .bind(&building.syndic_name)
        .bind(&building.syndic_email)
        .bind(&building.syndic_phone)
        .bind(&building.syndic_address)
        .bind(&building.syndic_office_hours)
        .bind(&building.syndic_emergency_contact)
        .bind(&slug)
        .bind(building.updated_at)
        .execute(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(Building {
            slug,
            ..building.clone()
        })
    }

    async fn delete(&self, id: Uuid) -> Result<bool, String> {
        let result = sqlx::query("DELETE FROM buildings WHERE id = $1")
            .bind(id)
            .execute(&self.pool)
            .await
            .map_err(|e| format!("Database error: {}", e))?;

        Ok(result.rows_affected() > 0)
    }

    async fn find_by_slug(&self, slug: &str) -> Result<Option<Building>, String> {
        let row = sqlx::query(
            r#"
            SELECT id, acp_id, name, address, city, postal_code, country, total_units, total_tantiemes, construction_year, syndic_name, syndic_email, syndic_phone, syndic_address, syndic_office_hours, syndic_emergency_contact, slug, created_at, updated_at
            FROM buildings
            WHERE slug = $1
            "#,
        )
        .bind(slug)
        .fetch_optional(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(row.map(|row| Building {
            id: row.get("id"),
            acp_id: row.get("acp_id"),
            name: row.get("name"),
            address: row.get("address"),
            city: row.get("city"),
            postal_code: row.get("postal_code"),
            country: row.get("country"),
            total_units: row.get("total_units"),
            total_tantiemes: row.get("total_tantiemes"),
            construction_year: row.get("construction_year"),
            syndic_name: row.get("syndic_name"),
            syndic_email: row.get("syndic_email"),
            syndic_phone: row.get("syndic_phone"),
            syndic_address: row.get("syndic_address"),
            syndic_office_hours: row.get("syndic_office_hours"),
            syndic_emergency_contact: row.get("syndic_emergency_contact"),
            slug: row.get("slug"),
            created_at: row.get("created_at"),
            updated_at: row.get("updated_at"),
        }))
    }

    /// Story 1.4 — Building + metrics via LEFT JOIN units agrégé.
    ///
    /// `SUM(quota::NUMERIC)` cast en NUMERIC pour rester Decimal strict (cf.
    /// ADR-0007/0008 + mémoire `no-f64-in-money`). Lorsqu'aucune unit
    /// n'existe, `SUM` renvoie NULL côté SQL → `COALESCE(..., 0)` ramène à
    /// `Decimal::ZERO` (jamais NaN, jamais panic).
    ///
    /// Cluster #433 : la colonne `units.quota` reste `DOUBLE PRECISION` côté
    /// schéma (migration territoire 1.2), mais le `::NUMERIC` côté SELECT
    /// produit un Decimal exact sur la somme — c'est la cible #433 sur la
    /// frontière infra↔domain pour cette story.
    async fn find_by_id_with_metrics(
        &self,
        id: Uuid,
    ) -> Result<Option<(Building, BuildingMetrics)>, String> {
        let row = sqlx::query(
            r#"
            SELECT
                b.id, b.acp_id, b.name, b.address, b.city, b.postal_code, b.country,
                b.total_units, b.total_tantiemes, b.construction_year,
                b.syndic_name, b.syndic_email, b.syndic_phone, b.syndic_address,
                b.syndic_office_hours, b.syndic_emergency_contact, b.slug,
                b.created_at, b.updated_at,
                COALESCE(COUNT(u.id)::INT, 0)                              AS units_count,
                COALESCE(SUM(u.quota::NUMERIC), 0::NUMERIC)                AS quota_sum
            FROM buildings b
            LEFT JOIN units u ON u.building_id = b.id
            WHERE b.id = $1
            GROUP BY b.id
            "#,
        )
        .bind(id)
        .fetch_optional(&self.pool)
        .await
        .map_err(|e| format!("Database error: {}", e))?;

        Ok(row.map(|row| {
            let units_count: i32 = row.try_get("units_count").unwrap_or(0);
            let quota_sum: Decimal = row.try_get("quota_sum").unwrap_or(Decimal::ZERO);
            let building = Building {
                id: row.get("id"),
                acp_id: row.get("acp_id"),
                name: row.get("name"),
                address: row.get("address"),
                city: row.get("city"),
                postal_code: row.get("postal_code"),
                country: row.get("country"),
                total_units: row.get("total_units"),
                total_tantiemes: row.get("total_tantiemes"),
                construction_year: row.get("construction_year"),
                syndic_name: row.get("syndic_name"),
                syndic_email: row.get("syndic_email"),
                syndic_phone: row.get("syndic_phone"),
                syndic_address: row.get("syndic_address"),
                syndic_office_hours: row.get("syndic_office_hours"),
                syndic_emergency_contact: row.get("syndic_emergency_contact"),
                slug: row.get("slug"),
                created_at: row.get("created_at"),
                updated_at: row.get("updated_at"),
            };
            let metrics = BuildingMetrics {
                units_count,
                quota_sum,
            };
            (building, metrics)
        }))
    }
}
