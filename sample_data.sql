-- Sample plans data
INSERT INTO plans (plan_id, plan_name, plan_amount) VALUES 
('plan_001', 'Basic Plan', 299.00),
('plan_002', 'Premium Plan', 599.00),
('plan_003', 'Enterprise Plan', 999.00);

-- Sample Razorpay keys (test mode)
INSERT INTO razorpay_key (key_id, key_secret, mode, status) VALUES 
('rzp_test_sample_key', 'sample_secret_key', 'test', 1);