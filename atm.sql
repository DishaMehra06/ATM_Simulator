
CREATE DATABASE IF NOT EXISTS atm_db;
USE atm_db;

CREATE TABLE IF NOT EXISTS accounts (
    account_no INT PRIMARY KEY,
    pin INT NOT NULL,
    balance DECIMAL(10,2) NOT NULL
);


INSERT INTO accounts (account_no, pin, balance) VALUES
(1001, 1234, 5000.00),
(1002, 2345, 3000.00),
(1003, 3456, 10000.00);
