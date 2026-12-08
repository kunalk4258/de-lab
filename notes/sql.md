# SQL notes
## NULL
- NULL equals nothing. Test with IS NULL, never = NULL.
## Anti-join (rows with no match)
- LEFT JOIN, then WHERE right_table.key IS NULL.

# SQL — Quick Revision

## 1. Basic SELECT

SELECT column1, column2
FROM table_name;

| Syntax | Purpose |
|---|---|
| SELECT * | All columns |
| SELECT col1, col2 | Specific columns |
| DISTINCT | Unique combinations of selected columns |
| FROM | Source table |

## 2. Filtering — WHERE

SELECT *
FROM Employees
WHERE salary > 40000;

### Comparison Operators

| Operator | Meaning |
|---|---|
| `=` | Equal |
| `!=`, `<>` | Not equal |
| `>` / `<` | Greater / Less |
| `>=` / `<=` | Greater / Less than or equal |

### Logical Operators

| Operator | Meaning |
|---|---|
| `AND` | Both conditions TRUE |
| `OR` | At least one TRUE |
| `NOT` | Reverses condition |

### Other Filtering Operators

| Operator | Purpose | Example |
|---|---|---|
| `BETWEEN` | Inclusive range | `salary BETWEEN 20000 AND 50000` |
| `IN` | Match any listed value | `dept IN (10, 20)` |
| `NOT IN` | Exclude listed values | `dept NOT IN (10, 20)` |
| `LIKE` | Pattern matching | `name LIKE 'A%'` |
| `NOT LIKE` | Exclude pattern | `name NOT LIKE 'A%'` |

**Remember:**
- `BETWEEN` includes both endpoints.
- `IN` is equivalent to multiple equality conditions joined by OR.
- `NOT IN` can behave unexpectedly if the list contains NULL.
- `NULL` cannot be checked using `= NULL`; use `IS NULL` / `IS NOT NULL`.

### LIKE Wildcards

| Pattern | Meaning |
|---|---|
| `'A%'` | Starts with A |
| `'%A'` | Ends with A |
| `'%an%'` | Contains an |
| `'_a%'` | Second character is a |
| `'A_'` | A followed by exactly one character |

- `%` = Zero or more characters
- `_` = Exactly one character

## 3. Sorting — ORDER BY

```sql
SELECT *
FROM Employees
ORDER BY salary DESC;
```

| Keyword | Meaning |
|---|---|
| `ASC` | Ascending (default) |
| `DESC` | Descending |

Multiple columns:

ORDER BY department_id ASC, salary DESC;

Sorts by department first, then salary within each department.

## 4. LIMIT & OFFSET

SELECT *
FROM Employees
ORDER BY salary DESC
LIMIT 5 OFFSET 10;

| Keyword | Purpose |
|---|---|
| `LIMIT n` | Return maximum n rows |
| `OFFSET n` | Skip first n rows |

**Pagination formula:**

`OFFSET = (Page Number - 1) * Page Size`

Example: Page 3 with 10 records per page → `LIMIT 10 OFFSET 20`.

*Note: LIMIT/OFFSET syntax varies across SQL databases.*

## 5. JOIN — Combining Tables

**Purpose:** Retrieve related information stored in different tables.

### Primary Key vs Foreign Key

| Primary Key | Foreign Key |
|---|---|
| Uniquely identifies a row | References a key in another table |
| Cannot contain NULL | Can contain NULL unless restricted |
| Unique | Can have duplicate values |

### INNER JOIN

Returns only matching records from both tables.

SELECT m.title, b.rating
FROM Movies m
INNER JOIN BoxOffice b
ON m.id = b.movie_id;

**Remember:**
- `JOIN` = `INNER JOIN` by default.
- `ON` defines the matching condition.
- Unmatched rows are excluded.
- Table aliases (`m`, `b`) make queries shorter.

## 6. Common Query Patterns

```sql
-- Unique departments
SELECT DISTINCT department_id
FROM Employees;

-- Salary within a range
SELECT *
FROM Employees
WHERE salary BETWEEN 30000 AND 50000;

-- Match multiple departments
SELECT *
FROM Employees
WHERE department_id IN (10, 20, 30);

-- Names starting with A
SELECT *
FROM Employees
WHERE name LIKE 'A%';

-- Top 5 salaries
SELECT *
FROM Employees
ORDER BY salary DESC
LIMIT 5;

-- INNER JOIN
SELECT m.title, b.rating
FROM Movies m
JOIN BoxOffice b
ON m.id = b.movie_id;
```

## 7. Important Differences

| Concept | Difference |
|---|---|
| `WHERE` vs `HAVING` | WHERE filters rows; HAVING filters groups |
| `BETWEEN` vs `IN` | Range vs specific values |
| `ASC` vs `DESC` | Low to high vs high to low |
| `LIMIT` vs `OFFSET` | Number returned vs number skipped |
| `DISTINCT` vs `GROUP BY` | Removes duplicate result rows vs forms groups |
| `JOIN` vs `INNER JOIN` | Same meaning |
| `=` vs `LIKE` | Exact comparison vs pattern matching |

## 8. SQL Query Execution Order

Logical processing order (simplified):

1. `FROM` / `JOIN`
2. `ON`
3. `WHERE`
4. `GROUP BY`
5. `HAVING`
6. `SELECT`
7. `DISTINCT`
8. `ORDER BY`
9. `LIMIT` / `OFFSET`

**Important:** SQL is written in a different order from the logical processing order.
