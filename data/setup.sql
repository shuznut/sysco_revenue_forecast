CREATE TABLE customer (
    Cust_ID INT,
    Customer_Name TEXT,
    Month TEXT,
    Week INT,
    Product TEXT,
    Revenue FLOAT,
    Cases FLOAT
);

INSERT INTO customer VALUES
(1,'Customer 1','January',1,'Milk',141,2),
(1,'Customer 1','January',1,'Chicken',242,3),
(1,'Customer 1','January',2,'Milk',352,20),
(1,'Customer 1','January',2,'Chicken',14,0.5),
(2,'Customer 2','January',1,'Milk',153,2.5),
(2,'Customer 2','January',2,'Butter',120,4),
(2,'Customer 2','January',2,'Strawberries',82.3,10),
(3,'Customer 3','January',3,'Chicken',24.7,1.5);


CREATE TABLE general_info (
    Cust_ID INT,
    State TEXT,
    Cuisine TEXT,
    Tenure FLOAT
);

INSERT INTO general_info VALUES
(1,'TX','American',1.5),
(2,'AL','American',8),
(3,'GA','Asian',4);

SELECT Cust_ID, Week, SUM(Revenue), SUM(Cases)
FROM customer
GROUP BY Cust_ID, Week;