
# CareSync GitHub API Ingestion

## Project Overview
An end-to-end Azure Data Engineering project that extracts data from GitHub REST APIs using Azure Data Factory.

## Technologies
- GitHub REST API
- Azure Data Factory
- Azure Data Lake Storage Gen2
- Azure Key Vault
- Azure Databricks
- PySpark
- Power BI

## Data Sources
- GitHub Commits API
- GitHub Issues API
- GitHub Pull Requests API

## Architecture
GitHub REST API → Azure Data Factory → ADLS Gen2 → Databricks → Power BI

## Ingestion Strategy
- Initial Load
- Incremental Load
- API Pagination
- Watermark Management
