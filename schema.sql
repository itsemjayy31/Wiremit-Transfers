-- ==========================================
-- WIREMIT TRANSFERS DATABASE
-- ==========================================

-- 1. CUSTOMERS TABLE
CREATE TABLE customers (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 2. RECIPIENTS TABLE
CREATE TABLE recipients (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(30) NOT NULL,

    FOREIGN KEY (customer_id) REFERENCES customers(id),
    UNIQUE (id, customer_id)
);

-- 3. TRANSFERS TABLE
CREATE TABLE transfers (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    recipient_id INTEGER NOT NULL,
    amount NUMERIC(12,2) NOT NULL,
    fee NUMERIC(12,2) NOT NULL,
    total NUMERIC(12,2) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (recipient_id, customer_id)
        REFERENCES recipients(id, customer_id),

    CONSTRAINT valid_amount CHECK (amount BETWEEN 10 AND 1000),
    CONSTRAINT valid_fee CHECK (fee >= 2),
    CONSTRAINT valid_total CHECK (total = amount + fee),
    CONSTRAINT valid_status CHECK (
        status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')
    )
);

-- ==========================================
-- SAMPLE DATA
-- ==========================================

INSERT INTO customers (full_name, email) VALUES
('John Moyo', 'john@example.com'),
('Sarah Ncube', 'sarah@example.com'),
('David Dube', 'david@example.com');

INSERT INTO recipients (customer_id, full_name, phone_number) VALUES
(1, 'Peter Moyo', '+263771111111'),
(1, 'Mary Moyo', '+263772222222'),
(2, 'Grace Ncube', '+263773333333'),
(3, 'James Dube', '+263774444444');

INSERT INTO transfers
(customer_id, recipient_id, amount, fee, total, status, created_at)
VALUES
(1, 1, 100, 3, 103, 'PAID', CURRENT_TIMESTAMP - INTERVAL '5 days'),
(1, 2, 50, 2, 52, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '2 hours'),
(1, 1, 200, 6, 206, 'FAILED', CURRENT_TIMESTAMP - INTERVAL '3 days'),
(1, 2, 20, 2, 22, 'CANCELLED', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(2, 3, 500, 15, 515, 'PAID', CURRENT_TIMESTAMP - INTERVAL '4 days'),
(2, 3, 10, 2, 12, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '3 hours'),
(2, 3, 1000, 30, 1030, 'PAID', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(3, 4, 75, 2.25, 77.25, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '30 minutes'),
(3, 4, 150, 4.5, 154.5, 'FAILED', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(3, 4, 300, 9, 309, 'PAID', CURRENT_TIMESTAMP - INTERVAL '6 days');