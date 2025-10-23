# SQL Progress Tracker - Data Engineering Focus

**Progress Summary:** 4/75 (5%) Complete | Easy: 1/25 (4%) | Medium: 3/35 (9%) | Hard: 0/15

**Strategy:** Master SQL fundamentals first, then advanced data engineering concepts

---

## 1. Basic Queries & Filtering (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ✅ | Easy | LC 595: Big Countries | **Pattern:** Basic WHERE with OR condition<br>**Steps:** SELECT name, population, area FROM World WHERE area >= 3000000 OR population >= 25000000 |
| ☐ | Easy | LC 1757: Recyclable and Low Fat Products | |
| ☐ | Easy | LC 584: Find Customer Referee | |
| ☐ | Easy | LC 183: Customers Who Never Order | |
| ☐ | Easy | LC 1148: Article Views I | |
| ☐ | Medium | LC 1965: Employees With Missing Information | |
| ☐ | Medium | LC 1581: Customer Who Visited but Did Not Make Any Transactions | |
| ☐ | Hard | LC 185: Department Top Three Salaries | |

---

## 2. Joins & Relationships (10 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 1378: Replace Employee ID With The Unique Identifier | |
| ☐ | Easy | LC 1068: Product Sales Analysis I | |
| ☐ | Easy | LC 577: Employee Bonus | |
| ☐ | Easy | LC 1661: Average Time of Process per Machine | |
| ☐ | Medium | LC 1934: Confirmation Rate | |
| ☐ | Medium | LC 1193: Monthly Transactions I | |
| ☐ | Medium | LC 1174: Immediate Food Delivery II | |
| ☐ | Medium | LC 550: Game Play Analysis IV | |
| ☐ | Hard | LC 569: Median Employee Salary | |
| ☐ | Hard | LC 579: Find Cumulative Salary of an Employee | |

---

## 3. Aggregations & GROUP BY (12 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 1251: Average Selling Price | |
| ☐ | Easy | LC 1075: Project Employees I | |
| ☐ | Easy | LC 1633: Percentage of Users Attended a Contest | |
| ☐ | Easy | LC 1211: Queries Quality and Percentage | |
| ☐ | Easy | LC 1141: User Activity for the Past 30 Days I | |
| ☐ | Medium | LC 1158: Market Analysis I | |
| ☐ | Medium | LC 1045: Customers Who Bought All Products | |
| ☐ | Medium | LC 1070: Product Sales Analysis III | |
| ☐ | Medium | LC 1204: Last Person to Fit in the Bus | |
| ☐ | Medium | LC 1164: Product Price at a Given Date | |
| ☐ | Hard | LC 1127: User Purchase Platform | |
| ☐ | Hard | LC 1336: Number of Transactions per Visit | |

---

## 4. Window Functions (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 1873: Calculate Special Bonus | |
| ✅ | Medium | LC 178: Rank Scores | **Pattern:** DENSE_RANK window function for consecutive ranking<br>**Steps:** SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) as rank FROM Scores ORDER BY score DESC |
| ✅ | Medium | LC 176: Second Highest Salary | **Pattern:** Subquery with MAX and conditional filtering<br>**Steps:** SELECT MAX(salary) as SecondHighestSalary FROM Employee WHERE salary < (SELECT MAX(salary) FROM Employee) |
| ☐ | Medium | LC 177: Nth Highest Salary | |
| ✅ | Medium | LC 184: Department Highest Salary | **Pattern:** JOIN with tuple-based subquery filtering<br>**Steps:** INNER JOIN Employee & Department; WHERE (departmentId, salary) IN (SELECT departmentId, MAX(salary) FROM Employee GROUP BY departmentId) |
| ☐ | Medium | LC 626: Exchange Seats | |
| ☐ | Hard | LC 601: Human Traffic of Stadium | |
| ☐ | Hard | LC 262: Trips and Users | |

---

## 5. Date & Time Functions (7 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 1890: The Latest Login in 2020 | |
| ☐ | Easy | LC 1741: Find Total Time Spent by Each Employee | |
| ☐ | Medium | LC 1393: Capital Gain/Loss | |
| ☐ | Medium | LC 1321: Restaurant Growth | |
| ☐ | Medium | LC 1308: Running Total for Different Genders | |
| ☐ | Hard | LC 1225: Report Contiguous Dates | |
| ☐ | Hard | LC 1454: Active Users | |

---

## 6. String Functions & Pattern Matching (6 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 1667: Fix Names in a Table | |
| ☐ | Easy | LC 1484: Group Sold Products By The Date | |
| ☐ | Medium | LC 1527: Patients With a Condition | |
| ☐ | Medium | LC 1517: Find Users With Valid E-Mails | |
| ☐ | Hard | LC 1892: Page Recommendations II | |
| ☐ | Hard | LC 1767: Find the Subtasks That Did Not Execute | |

---

## 7. Subqueries & CTEs (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Easy | LC 1978: Employees Whose Manager Left the Company | |
| ☐ | Medium | LC 1907: Count Salary Categories | |
| ☐ | Medium | LC 1596: The Most Frequently Ordered Products for Each Customer | |
| ☐ | Medium | LC 1549: The Most Recent Orders for Each Product | |
| ☐ | Medium | LC 1532: The Most Recent Three Orders | |
| ☐ | Hard | LC 1384: Total Sales Amount by Year | |
| ☐ | Hard | LC 1369: Get the Second Most Recent Activity | |
| ☐ | Hard | LC 1194: Tournament Winners | |

---

## 8. Advanced Analytics (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 1264: Page Recommendations | |
| ☐ | Medium | LC 1205: Monthly Transactions II | |
| ☐ | Medium | LC 1112: Highest Grade For Each Student | |
| ☐ | Medium | LC 1098: Unpopular Books | |
| ☐ | Hard | LC 1479: Sales by Day of the Week | |
| ☐ | Hard | LC 1412: Find the Quiet Students in All Exams | |
| ☐ | Hard | LC 1355: Activity Participants | |
| ☐ | Hard | LC 1159: Market Analysis II | |

---

## 9. Data Engineering Specific (8 problems)

| Status | Difficulty | Problem | Approach/Hint |
|--------|------------|---------|---------------|
| ☐ | Medium | LC 1440: Evaluate Boolean Expression | |
| ☐ | Medium | LC 1421: NPV Queries | |
| ☐ | Medium | LC 1398: Customers Who Bought Products A and B but Not C | |
| ☐ | Medium | LC 1364: Number of Trusted Contacts of a Customer | |
| ☐ | Hard | LC 1635: Hopper Company Queries I | |
| ☐ | Hard | LC 1645: Hopper Company Queries II | |
| ☐ | Hard | LC 1651: Hopper Company Queries III | |
| ☐ | Hard | LC 1613: Find the Missing IDs | |

---

## Easy Problems Priority List (25 total)

**Phase 1: Master these SQL fundamentals first**

1. **Basic Queries (5):** Big Countries, Recyclable Products, Customer Referee, Customers Who Never Order, Article Views
2. **Simple Joins (4):** Replace Employee ID, Product Sales Analysis I, Employee Bonus, Average Time per Machine
3. **Basic Aggregations (5):** Average Selling Price, Project Employees I, Contest Percentage, Queries Quality, User Activity
4. **Simple Analytics (3):** Calculate Special Bonus, Latest Login, Total Time Spent
5. **String Operations (2):** Fix Names, Group Sold Products
6. **Basic Subqueries (1):** Employees Whose Manager Left

---

## Key SQL Concepts for Data Engineering

**Essential Skills:**
- **Complex JOINs** (INNER, LEFT, RIGHT, FULL OUTER, SELF)
- **Window Functions** (ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD)
- **Aggregations** (GROUP BY, HAVING, ROLLUP, CUBE)
- **CTEs and Subqueries** (WITH clauses, correlated subqueries)
- **Date/Time Functions** (DATE_TRUNC, EXTRACT, INTERVAL)
- **String Functions** (REGEXP, LIKE, SUBSTRING, CONCAT)

**Data Engineering Focus:**
- **Data Quality** (NULL handling, duplicates, data validation)
- **Performance** (Query optimization, indexing concepts)
- **ETL Patterns** (UPSERT, slowly changing dimensions)
- **Analytics** (Cohort analysis, funnel analysis, retention)

---

## Notes Section

**Key Patterns Learned:**

**Common Mistakes to Avoid:**

**Next Focus Areas:**
- Complete all 25 easy problems first
- Focus on window functions and CTEs for medium problems
- Practice complex analytical queries for hard problems

**Interview Preparation:**
- Practice explaining query execution plans
- Understand indexing and performance optimization
- Know common data warehouse patterns