CREATE DATABASE razorpay;
USE razorpay;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL UNIQUE,
    name VARCHAR(50),
    email VARCHAR(100),
    phone VARCHAR(20),
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT chk_email_or_phone
        CHECK (email IS NOT NULL OR phone IS NOT NULL)
);
CREATE TABLE plans (
    id INT AUTO_INCREMENT PRIMARY KEY,
    plan_id VARCHAR(36) NOT NULL UNIQUE,
    plan_name VARCHAR(100),
    plan_amount DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    plan_id VARCHAR(36) NOT NULL,
    razorpay_order_id VARCHAR(40) NOT NULL UNIQUE,
    amount DECIMAL(10,2),
    currency VARCHAR(10) DEFAULT 'INR',
    status ENUM('CREATED','PENDING','FAILED','ATTEMPTED','PAID') DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_orders_user
        FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_orders_plan
        FOREIGN KEY (plan_id)
        REFERENCES plans(plan_id)
        ON DELETE CASCADE
);
CREATE TABLE payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    razorpay_payment_id VARCHAR(40) NOT NULL UNIQUE,
    razorpay_order_id VARCHAR(40),
    amount DECIMAL(10,2),
    status ENUM('PAID','PENDING','FAILED','CANCELLED') DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_payments_user
        FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_payments_order
        FOREIGN KEY (razorpay_order_id)
        REFERENCES orders(razorpay_order_id)
        ON DELETE CASCADE
);
CREATE TABLE razorpay_key (
    id INT AUTO_INCREMENT PRIMARY KEY,
    key_id VARCHAR(255),
    key_secret VARCHAR(255),
    mode  ENUM('test', 'live') NOT NULL,
    status TINYINT DEFAULT 1
);
CREATE TABLE webhook_events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    event_id VARCHAR(255) NOT NULL UNIQUE,
    event_type VARCHAR(100),
    payload JSON NOT NULL,
    received_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO plans (plan_id, plan_name, plan_amount)
VALUES
(UUID(), '1 Month - 50GB', 500),
(UUID(), '3 Months - 100GB', 1000),
(UUID(), '6 Months - 150GB', 1500);

INSERT INTO razorpay_key (key_id, key_secret, mode, status)
VALUES ('rzp_test_SBDImoeUicutvK', 'MhE7JL4SkkYPkg5z1uapwzsP', 'test', 1);
