
# SQL Revision Sheet

> Quick revision notes for SQL. Updated lesson by lesson.

## 1. SELECT

```sql
SELECT column1, column2
FROM table_name;

SELECT *
FROM table_name;
```

- `SELECT` retrieves data.
- `*` selects all columns.
- `DISTINCT` removes duplicate rows.

```sql
SELECT DISTINCT department
FROM employees;
```

## 2. WHERE — Filtering

```sql
SELECT *
FROM employees
WHERE salary > 50000;
```

**Comparison operators:** `=`, `!=`, `<>`, `>`, `<`, `>=`, `<=`

**Logical operators:** `AND`, `OR`, `NOT`

**Other operators:**

| Operator | Use |
|---|---|
| `BETWEEN` | Checks an inclusive range |
| `IN` | Matches any value in a list |
| `LIKE` | Pattern matching |
| `IS NULL` | Checks missing values |
| `IS NOT NULL` | Checks non-missing values |

```sql
WHERE salary BETWEEN 30000 AND 60000;
WHERE department IN ('IT', 'HR');
WHERE name LIKE 'A%';
```

**LIKE wildcards:**
- `%` — Any number of characters, including zero.
- `_` — Exactly one character.

## 3. ORDER BY, LIMIT & OFFSET

```sql
SELECT *
FROM employees
ORDER BY salary DESC
LIMIT 5 OFFSET 10;
```

- `ASC` — Ascending (default).
- `DESC` — Descending.
- `LIMIT` — Maximum number of rows returned.
- `OFFSET` — Number of rows skipped.

**Pagination formula:**

`OFFSET = (page_number - 1) × page_size`

## 4. JOINS

Used to combine rows from multiple tables using related columns.

```sql
SELECT *
FROM employees e
INNER JOIN departments d
ON e.department_id = d.id;
```

| JOIN | Result |
|---|---|
| `INNER JOIN` | Only matching rows |
| `LEFT JOIN` | All left-table rows + matching right rows |
| `RIGHT JOIN` | All right-table rows + matching left rows |
| `FULL OUTER JOIN` | All rows from both tables, matched where possible |

- `LEFT JOIN` is also called `LEFT OUTER JOIN`.
- Unmatched columns from the other table return `NULL`.
- Table aliases (`e`, `d`) make queries shorter.

## 5. OUTER JOINs — Lesson 7

Used when you need to retain unmatched rows from one or both tables.

```sql
SELECT *
FROM buildings b
LEFT JOIN employees e
ON b.building_name = e.building;
```

**Important:**
- `LEFT JOIN` keeps every row from the left table.
- Matching rows are returned from the right table.
- If no match exists, right-table columns contain `NULL`.
- Use `DISTINCT` when you need unique combinations.

```sql
SELECT DISTINCT building_name, role
FROM buildings
LEFT JOIN employees
ON building_name = building;
```

## 6. NULL — Lesson 8

`NULL` represents a missing or unknown value. It is not zero or an empty string.

```sql
-- Find missing values
WHERE building IS NULL;

-- Find non-missing values
WHERE building IS NOT NULL;
```

**Remember:**
- Never use `= NULL` or `!= NULL`.
- Use `IS NULL` and `IS NOT NULL`.
- Comparisons involving `NULL` generally return UNKNOWN, not TRUE or FALSE.
- `NULL` values need special handling in calculations and aggregate functions.

## 7. Expressions — Lesson 9

Expressions perform calculations or transformations directly inside a query.

```sql
SELECT
    title,
    domestic_sales + international_sales AS total_sales
FROM movies;
```

**Common arithmetic operators:**

| Operator | Operation |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `%` | Modulus (remainder) |

```sql
-- Convert sales into millions
SELECT (domestic_sales + international_sales) / 1000000 AS sales
FROM boxoffice;

-- Find even-numbered years
SELECT *
FROM movies
WHERE year % 2 = 0;
```

- `AS` assigns an alias to a column or expression.
- Expressions can be used in `SELECT`, `WHERE`, and other query clauses where appropriate.
- Integer division may discard the decimal portion, depending on the database.

## 8. Aggregate Functions — Lesson 10

Aggregate functions perform calculations across multiple rows and return a single value.

| Function | Purpose |
|---|---|
| `COUNT()` | Counts rows or non-NULL values |
| `SUM()` | Calculates total |
| `AVG()` | Calculates average |
| `MIN()` | Finds minimum value |
| `MAX()` | Finds maximum value |

```sql
SELECT COUNT(*) FROM employees;

SELECT SUM(salary) FROM employees;

SELECT AVG(salary) FROM employees;

SELECT MIN(salary), MAX(salary)
FROM employees;
```

**Important differences:**
- `COUNT(*)` counts all rows.
- `COUNT(column)` counts only non-NULL values.
- `SUM()`, `AVG()`, `MIN()`, and `MAX()` ignore NULL values.
- `COUNT(column)` returns `0` if there are no non-NULL values.
- `SUM()` and `AVG()` return `NULL` when there are no non-NULL values.

## 9. GROUP BY & HAVING — Lesson 11

`GROUP BY` groups rows with the same value so aggregate functions can calculate results for each group.

```sql
SELECT department, COUNT(*) AS employee_count
FROM employees
GROUP BY department;
```

**HAVING** filters groups after aggregation.

```sql
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 50000;
```

**WHERE vs HAVING**

| WHERE | HAVING |
|---|---|
| Filters individual rows | Filters groups |
| Applied before grouping | Applied after grouping |
| Usually used with regular conditions | Commonly used with aggregates |

**Remember:**
- `WHERE` filters rows before `GROUP BY`.
- `HAVING` filters groups after `GROUP BY`.
- Every selected column that is not aggregated generally needs to appear in `GROUP BY`.
- You can use both `WHERE` and `HAVING` in the same query.

## 10. SQL Query Execution Order — Lesson 12

SQL is written in one order but logically processed in another.

**Logical execution order:**

1. `FROM`
2. `JOIN` / `ON`
3. `WHERE`
4. `GROUP BY`
5. `HAVING`
6. `SELECT`
7. `DISTINCT`
8. `ORDER BY`
9. `LIMIT` / `OFFSET`

Example:

```sql
SELECT department, COUNT(*) AS total
FROM employees
WHERE salary > 30000
GROUP BY department
HAVING COUNT(*) > 5
ORDER BY total DESC
LIMIT 3;
```

**Important:**
- `WHERE` executes before `GROUP BY`.
- `HAVING` executes after `GROUP BY`.
- `SELECT` aliases are generally available in `ORDER BY`, but not in `WHERE` because `WHERE` executes earlier.
- This is the logical processing order; the database optimizer may physically execute operations differently.

---

## Quick Differences to Remember

| Concept | Key difference |
|---|---|
| `INNER JOIN` vs `LEFT JOIN` | Matching rows only vs all left rows |
| `NULL` vs `0` | Missing value vs numeric zero |
| `COUNT(*)` vs `COUNT(column)` | All rows vs non-NULL values |
| `WHERE` vs `HAVING` | Filters rows vs filters groups |
| `GROUP BY` vs `ORDER BY` | Groups rows vs sorts results |
| `DISTINCT` vs `GROUP BY` | Removes duplicates vs creates groups |

## Progress

- [x] Lessons 1–6: SELECT, filtering, sorting, JOINs
- [x] Lesson 7: OUTER JOINs
- [x] Lesson 8: NULLs
- [x] Lesson 9: Expressions
- [x] Lesson 10: Aggregate functions
- [x] Lesson 11: GROUP BY and HAVING
- [x] Lesson 12: Query execution order
- [ ] Lesson 13 onwards

**Last updated:** 10 December 2026