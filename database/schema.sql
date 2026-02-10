-- Crime Evidence Management System
-- Database Schema for Supabase (PostgreSQL)

-- =============================================================
-- Users Table
-- =============================================================
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL CHECK (role IN ('officer', 'custodian', 'analyst', 'prosecutor', 'auditor', 'admin')),
    badge_number VARCHAR(50),
    department VARCHAR(255),
    avatar_url TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- =============================================================
-- Evidence Metadata Table
-- =============================================================
CREATE TABLE IF NOT EXISTS evidence_metadata (
    evidence_id VARCHAR(50) PRIMARY KEY,
    case_id VARCHAR(100) NOT NULL,
    evidence_type VARCHAR(50) NOT NULL CHECK (evidence_type IN ('physical', 'image', 'video', 'audio', 'document')),
    description TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'verified' CHECK (status IN ('verified', 'pending', 'tampered', 'sealed')),
    ipfs_cid VARCHAR(255),
    file_hash VARCHAR(128),
    file_name VARCHAR(255),
    file_size BIGINT,
    current_custodian UUID REFERENCES users(id),
    collected_by UUID REFERENCES users(id),
    collected_at TIMESTAMPTZ,
    location_latitude DOUBLE PRECISION,
    location_longitude DOUBLE PRECISION,
    location_address TEXT,
    tags TEXT[] DEFAULT '{}',
    blockchain_tx_id VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- =============================================================
-- Custody Transfers Table
-- =============================================================
CREATE TABLE IF NOT EXISTS custody_transfers (
    transfer_id VARCHAR(50) PRIMARY KEY,
    evidence_id VARCHAR(50) REFERENCES evidence_metadata(evidence_id),
    from_user_id UUID REFERENCES users(id),
    to_user_id UUID REFERENCES users(id),
    reason TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected')),
    expected_return_date TIMESTAMPTZ,
    notes TEXT,
    blockchain_tx_id VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    resolved_at TIMESTAMPTZ
);

-- =============================================================
-- Audit Logs Table
-- =============================================================
CREATE TABLE IF NOT EXISTS audit_logs (
    id BIGSERIAL PRIMARY KEY,
    evidence_id VARCHAR(50) REFERENCES evidence_metadata(evidence_id),
    action VARCHAR(100) NOT NULL,
    user_id UUID REFERENCES users(id),
    details JSONB,
    blockchain_tx_id VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- =============================================================
-- Indexes
-- =============================================================
CREATE INDEX IF NOT EXISTS idx_evidence_case_id ON evidence_metadata(case_id);
CREATE INDEX IF NOT EXISTS idx_evidence_status ON evidence_metadata(status);
CREATE INDEX IF NOT EXISTS idx_evidence_type ON evidence_metadata(evidence_type);
CREATE INDEX IF NOT EXISTS idx_evidence_custodian ON evidence_metadata(current_custodian);
CREATE INDEX IF NOT EXISTS idx_custody_evidence ON custody_transfers(evidence_id);
CREATE INDEX IF NOT EXISTS idx_custody_status ON custody_transfers(status);
CREATE INDEX IF NOT EXISTS idx_audit_evidence ON audit_logs(evidence_id);
CREATE INDEX IF NOT EXISTS idx_audit_user ON audit_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_audit_created ON audit_logs(created_at DESC);
