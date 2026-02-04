# Razorpay Subscription System

FastAPI backend for Razorpay subscription system with MySQL database.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env`:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=razorpay
JWT_SECRET_KEY=your_jwt_secret_key_here
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
RAZORPAY_KEY_ID=your_razorpay_key_id
RAZORPAY_KEY_SECRET=your_razorpay_key_secret
RAZORPAY_WEBHOOK_SECRET=your_webhook_secret
```

3. Setup database:
```bash
mysql -u root -p < razorpay.sql
mysql -u root -p razorpay < sample_data.sql
```

4. Run the application:
```bash
python main.py
```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login

### Plans
- `GET /plans` - Get all subscription plans

### Orders
- `POST /orders/create` - Create Razorpay order

### Payments
- `POST /payments/verify` - Verify payment signature

### Webhook
- `POST /webhook/razorpay` - Razorpay webhook handler

## Frontend Integration

The frontend should:
1. Fetch plans from `GET /plans`
2. Create order via `POST /orders/create`
3. Use Razorpay checkout with the order details
4. Verify payment via `POST /payments/verify`

Never expose `RAZORPAY_KEY_SECRET` to frontend - only use `RAZORPAY_KEY_ID`.