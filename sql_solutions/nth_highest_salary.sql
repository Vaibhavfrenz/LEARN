-- LeetCode 177: Nth Highest Salary
-- 
-- Write a SQL query to get the nth highest salary from the Employee table. 
-- If there is no nth highest salary, the query should report null.
--
-- Table: Employee
-- +-------------+------+
-- | Column Name | Type |
-- +-------------+------+
-- | id          | int  |
-- | salary      | int  |
-- +-------------+------+
--
-- id is the primary key column for this table.
-- Each row of this table contains information about the salary of an employee.
--
-- Example 1:
-- Input: Employee table:
-- +----+--------+
-- | id | salary |
-- +----+--------+
-- | 1  | 100    |
-- | 2  | 200    |
-- | 3  | 300    |
-- +----+--------+
-- n = 2
--
-- Output:
-- +------------------------+
-- | getNthHighestSalary(2) |
-- +------------------------+
-- | 200                    |
-- +------------------------+
--
-- Example 2:
-- Input: Employee table:
-- +----+--------+
-- | id | salary |
-- +----+--------+
-- | 1  | 100    |
-- +----+--------+
-- n = 2
--
-- Output:
-- +------------------------+
-- | getNthHighestSalary(2) |
-- +------------------------+
-- | null                   |
-- +------------------------+
--
-- Constraints: 1 <= n <= 1000

-- TODO: Write your solution here
CREATE OR REPLACE FUNCTION getnthhighestsalary(n INT)
RETURNS INT AS $$
  SELECT salary FROM (
    SELECT DISTINCT salary
    FROM Employee
    ORDER BY salary DESC
    OFFSET n - 1 LIMIT 1
  ) t;
$$ LANGUAGE SQL;