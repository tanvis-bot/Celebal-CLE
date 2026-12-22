# Week 09 – Data Governance Fundamentals

## Objective
Implement data governance using Databricks Unity Catalog, including access permissions, column masking, row filtering, metadata management, and table lineage.

## Platform and Tools
- Databricks Free Edition
- Unity Catalog
- Databricks SQL
- Delta Lake
- GitHub

## Tasks Completed

### 1. Catalog and Table Setup
- Explored the `cle_catalog` catalog and `week6_schema` schema.
- Created the `employee_data` practice table.
- Inserted four sample employee records.

### 2. Access Control
- Identified the current user using `current_user()`.
- Granted SELECT permission on the employee table to the current user.
- Verified the grant using `SHOW GRANTS`.

### 3. Column Masking
- Created the `mask_salary` SQL function.
- Applied the function to the `salary` column.
- Verified that salary values were masked as `0`.

### 4. Row Filtering
- Created the `filter_employee_rows` SQL function.
- Applied the row filter to the `department` column.
- Verified that only Engineering department records were visible to the current user.

### 5. Metadata Management
- Added a comment to the salary column.
- Added the column tag `sensitivity = confidential`.
- Added a table-level comment.
- Added table tags:
  - `classification = internal`
  - `purpose = training`

### 6. Table Lineage and Ownership
Explored the table in Catalog Explorer and verified:
- Table owner: `tanvi.s.ballal@gmail.com`
- Table type: Managed
- Data source: Delta
- Upstream and downstream notebook lineage entries were visible.

## Access Matrix

| Principal | Table Permission | Salary Visibility | Row Visibility |
|---|---|---|---|
| Current user | SELECT granted | Masked as 0 | Engineering only |
| Admin group | Not independently verified | Configured to see actual salary | Configured to see all departments |
| Other users | Not verified | Masked by default | Engineering only when granted SELECT |

**Note:** Admin group membership and access for other users were not independently tested.

## Outcome
Successfully practised Unity Catalog governance features, including table permissions, column masking, row filtering, metadata tagging, ownership inspection, and lineage exploration.