SELECT
d.name as Department, 
e.name as Employee,
Salary
FROM
Department d
Inner join 
Employee e 
on d.id = e.departmentId
where (e.DepartmentId, e.salary) in (SELECT DepartmentId, max(salary) as salary from Employee group by 1)


