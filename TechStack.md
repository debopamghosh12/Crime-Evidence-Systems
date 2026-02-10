# Tech Stack Documentation
# Crime Evidence Management System

**Version:** 1.0  
**Last Updated:** February 10, 2026  
**Project Type:** Blockchain-Based Evidence Management Platform  
**Architecture:** Full-Stack Web Application with Distributed Ledger

---

## Table of Contents

1. [System Architecture Overview](#system-architecture-overview)
2. [Frontend Stack](#frontend-stack)
3. [Backend Stack](#backend-stack)
4. [Database & Storage](#database--storage)
5. [Blockchain Infrastructure](#blockchain-infrastructure)
6. [Authentication & Security](#authentication--security)
7. [AI & ML Services](#ai--ml-services)
8. [DevOps & Hosting](#devops--hosting)
9. [Development Tools](#development-tools)
10. [Package Dependencies](#package-dependencies)
11. [Environment Configuration](#environment-configuration)
12. [Setup Instructions](#setup-instructions)
13. [API Documentation](#api-documentation)
14. [Performance & Monitoring](#performance--monitoring)

---

## 1. System Architecture Overview

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                            │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Next.js Frontend (React + Tailwind CSS)                 │   │
│  │  - Dashboard UI                                          │   │
│  │  - Evidence Registration Forms                           │   │
│  │  - Chain-of-Custody Visualization                        │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              ↕ HTTPS/REST
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION LAYER                          │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  FastAPI Backend (Python)                                │   │
│  │  - REST API Endpoints                                    │   │
│  │  - Business Logic                                        │   │
│  │  - Request Validation                                    │   │
│  │  - JWT Authentication                                    │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              ↕
        ┌─────────────────────────────────────────┐
        │                                         │
        ↓                                         ↓
┌──────────────────┐                    ┌──────────────────────┐
│  DATA LAYER      │                    │  BLOCKCHAIN LAYER    │
│                  │                    │                      │
│  Supabase        │                    │  Hyperledger Fabric  │
│  (PostgreSQL)    │                    │  - Peer Nodes        │
│                  │                    │  - Orderer           │
│  - User metadata │                    │  - Chaincode         │
│  - System logs   │                    │  - MSP (CA)          │
│  - Cache         │                    │  - State DB          │
└──────────────────┘                    └──────────────────────┘
        ↕                                         ↕
        │                                         │
        └─────────────┬───────────────────────────┘
                      ↓
            ┌──────────────────────┐
            │  STORAGE LAYER       │
            │                      │
            │  IPFS Network        │
            │  - File Storage      │
            │  - Content Addressing│
            │  - CID Management    │
            └──────────────────────┘
```

### Technology Stack Summary

| Layer | Technology | Purpose |
|-------|------------|---------|
| **Frontend** | Next.js 14+, React 18+, Tailwind CSS | User interface, responsive design |
| **Backend** | FastAPI (Python 3.11+) | REST API, business logic, blockchain integration |
| **Database** | Supabase (PostgreSQL) | User data, metadata, caching |
| **Blockchain** | Hyperledger Fabric 2.5+ | Immutable ledger, smart contracts |
| **Storage** | IPFS (go-ipfs) | Decentralized file storage |
| **Auth** | Supabase Auth + JWT + X.509 | Multi-layer authentication |
| **AI/ML** | EasyOCR, Tesseract, LangGraph | OCR, document analysis, AI assistant |
| **Hosting** | Vercel (Frontend), Render (Backend), Docker (Blockchain) | Deployment infrastructure |

---

## 2. Frontend Stack

### Core Framework

**Next.js 14.x**
- **Version:** 14.2.0 or latest
- **Why:** App Router for better routing, server-side rendering (SSR), static site generation (SSG), API routes
- **Use Cases:**
  - Dashboard pages
  - Evidence detail views
  - Search interfaces
  - Authentication flows

**React 18.x**
- **Version:** 18.3.0 or latest
- **Why:** Component-based architecture, hooks, context API
- **Key Features Used:**
  - `useState`, `useEffect` for state management
  - `useContext` for global state
  - Custom hooks for blockchain interactions

### Styling & UI

**Tailwind CSS 3.x**
- **Version:** 3.4.0 or latest
- **Configuration:**
  ```javascript
  // tailwind.config.js
  module.exports = {
    darkMode: 'class',
    theme: {
      extend: {
        colors: {
          primary: {
            900: '#0A1628',
            800: '#1A2942',
            700: '#2A3F5F',
            600: '#3D5A80',
            // ... rest of palette
          },
          accent: {
            500: '#8B5CF6',
            // ... rest
          },
        },
        fontFamily: {
          sans: ['Inter', 'sans-serif'],
          mono: ['JetBrains Mono', 'monospace'],
          display: ['Poppins', 'sans-serif'],
        },
      },
    },
    plugins: [
      require('@tailwindcss/forms'),
      require('@tailwindcss/typography'),
    ],
  }
  ```

**shadcn/ui Components**
- **Why:** Pre-built, accessible components with Tailwind styling
- **Components Used:**
  - Button, Input, Select, Checkbox
  - Card, Alert, Badge
  - Dialog (Modal), Dropdown Menu
  - Table, Tabs

**Lucide React Icons**
- **Version:** Latest
- **Why:** Modern, consistent icon set
- **Installation:** `npm install lucide-react`

### State Management

**Zustand 4.x**
- **Version:** 4.5.0 or latest
- **Why:** Lightweight, simple API, TypeScript support
- **Use Cases:**
  - User authentication state
  - Evidence metadata caching
  - UI state (modals, sidebars)

**Example Store:**
```javascript
// stores/authStore.js
import { create } from 'zustand';

export const useAuthStore = create((set) => ({
  user: null,
  isAuthenticated: false,
  setUser: (user) => set({ user, isAuthenticated: true }),
  logout: () => set({ user: null, isAuthenticated: false }),
}));
```

### Data Fetching

**Axios 1.x**
- **Version:** 1.6.0 or latest
- **Why:** Promise-based HTTP client, interceptors for auth
- **Configuration:**
  ```javascript
  // lib/axios.js
  import axios from 'axios';

  const api = axios.create({
    baseURL: process.env.NEXT_PUBLIC_API_URL,
    timeout: 10000,
  });

  api.interceptors.request.use((config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  });

  export default api;
  ```

**React Query (TanStack Query) 5.x**
- **Version:** 5.0.0 or latest
- **Why:** Server state management, caching, automatic refetching
- **Use Cases:**
  - Evidence list fetching
  - Real-time blockchain data
  - Optimistic updates for custody transfers

### Form Handling

**React Hook Form 7.x**
- **Version:** 7.50.0 or latest
- **Why:** Performant form validation, less re-renders
- **Integration:** Works with Zod for schema validation

**Zod 3.x**
- **Version:** 3.22.0 or latest
- **Why:** TypeScript-first schema validation
- **Example:**
  ```typescript
  import { z } from 'zod';

  export const evidenceSchema = z.object({
    caseId: z.string().min(1, 'Case ID is required'),
    evidenceType: z.enum(['physical', 'image', 'video', 'audio', 'document']),
    description: z.string().min(10, 'Description must be at least 10 characters'),
    location: z.object({
      latitude: z.number(),
      longitude: z.number(),
    }).optional(),
  });
  ```

### Frontend Package Summary

```json
{
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "tailwindcss": "^3.4.0",
    "zustand": "^4.5.0",
    "axios": "^1.6.0",
    "@tanstack/react-query": "^5.0.0",
    "react-hook-form": "^7.50.0",
    "zod": "^3.22.0",
    "lucide-react": "^0.300.0",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "recharts": "^2.10.0",
    "date-fns": "^3.0.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0"
  },
  "devDependencies": {
    "typescript": "^5.3.0",
    "@types/react": "^18.2.0",
    "@types/node": "^20.10.0",
    "eslint": "^8.56.0",
    "eslint-config-next": "^14.2.0",
    "prettier": "^3.1.0",
    "prettier-plugin-tailwindcss": "^0.5.0"
  }
}
```

---

## 3. Backend Stack

### Core Framework

**FastAPI 0.110.x**
- **Version:** 0.110.0 or latest
- **Python Version:** 3.11 or 3.12
- **Why:**
  - High performance (async/await support)
  - Automatic API documentation (Swagger/OpenAPI)
  - Built-in data validation (Pydantic)
  - Easy integration with blockchain SDKs

**Project Structure:**
```
backend/
├── app/
│   ├── main.py                 # FastAPI app initialization
│   ├── config.py               # Configuration settings
│   ├── dependencies.py         # Dependency injection
│   │
│   ├── api/
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py         # Authentication endpoints
│   │   │   ├── evidence.py     # Evidence CRUD
│   │   │   ├── custody.py      # Custody transfer
│   │   │   ├── blockchain.py   # Blockchain interactions
│   │   │   └── ipfs.py         # IPFS file operations
│   │
│   ├── models/
│   │   ├── user.py             # User database models
│   │   ├── evidence.py         # Evidence models
│   │   └── audit.py            # Audit log models
│   │
│   ├── schemas/
│   │   ├── user.py             # Pydantic schemas for users
│   │   ├── evidence.py         # Pydantic schemas for evidence
│   │   └── responses.py        # API response schemas
│   │
│   ├── services/
│   │   ├── blockchain.py       # Hyperledger Fabric integration
│   │   ├── ipfs.py             # IPFS client wrapper
│   │   ├── auth.py             # JWT & X.509 handling
│   │   ├── hashing.py          # SHA-256 hashing
│   │   └── ocr.py              # OCR processing
│   │
│   ├── utils/
│   │   ├── logger.py           # Logging configuration
│   │   ├── security.py         # Security utilities
│   │   └── validators.py       # Custom validators
│   │
│   └── tests/
│       ├── test_evidence.py
│       ├── test_blockchain.py
│       └── test_auth.py
│
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

### Key Dependencies

**Core Framework:**
```txt
fastapi==0.110.0
uvicorn[standard]==0.27.0       # ASGI server
pydantic==2.6.0                 # Data validation
pydantic-settings==2.1.0        # Settings management
```

**Database:**
```txt
supabase==2.3.0                 # Supabase client
psycopg2-binary==2.9.9          # PostgreSQL adapter
sqlalchemy==2.0.25              # ORM (optional)
```

**Authentication:**
```txt
python-jose[cryptography]==3.3.0  # JWT handling
passlib[bcrypt]==1.7.4            # Password hashing
python-multipart==0.0.6           # File upload support
```

**Blockchain:**
```txt
# Note: Hyperledger Fabric SDK is primarily for Node.js
# For Python, use fabric-sdk-py (community-maintained) or REST gateway
fabric-sdk-py==0.9.0              # Fabric Python SDK
grpcio==1.60.0                    # gRPC for Fabric communication
protobuf==4.25.0                  # Protocol buffers
```

**IPFS:**
```txt
ipfshttpclient==0.8.0a2           # IPFS HTTP client for Python
```

**Hashing & Crypto:**
```txt
cryptography==41.0.7              # X.509 certificates, encryption
hashlib                           # Built-in SHA-256 (part of Python std lib)
```

**AI/ML:**
```txt
easyocr==1.7.0                    # OCR for image/document processing
pytesseract==0.3.10               # Alternative OCR engine
Pillow==10.2.0                    # Image processing
```

**Utilities:**
```txt
python-dotenv==1.0.0              # Environment variable management
httpx==0.26.0                     # Async HTTP client
aiofiles==23.2.1                  # Async file operations
```

**Testing:**
```txt
pytest==7.4.4
pytest-asyncio==0.23.3
httpx==0.26.0                     # For testing async endpoints
```

### FastAPI App Initialization

**main.py:**
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import auth, evidence, custody, blockchain, ipfs
from app.config import settings

app = FastAPI(
    title="Crime Evidence Management System",
    description="Blockchain-based evidence management API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(evidence.router, prefix="/api/v1/evidence", tags=["Evidence"])
app.include_router(custody.router, prefix="/api/v1/custody", tags=["Custody"])
app.include_router(blockchain.router, prefix="/api/v1/blockchain", tags=["Blockchain"])
app.include_router(ipfs.router, prefix="/api/v1/ipfs", tags=["IPFS"])

@app.get("/")
def root():
    return {"message": "Crime Evidence Management API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

---

## 4. Database & Storage

### Primary Database: Supabase (PostgreSQL)

**Why Supabase:**
- Managed PostgreSQL with real-time subscriptions
- Built-in authentication
- Row-level security (RLS)
- Auto-generated REST APIs
- Free tier available

**Connection:**
```python
from supabase import create_client, Client

supabase: Client = create_client(
    supabase_url=settings.SUPABASE_URL,
    supabase_key=settings.SUPABASE_KEY
)
```

**Database Schema:**

```sql
-- Users Table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    full_name VARCHAR(255),
    role VARCHAR(50) CHECK (role IN ('officer', 'custodian', 'analyst', 'prosecutor', 'auditor')),
    badge_number VARCHAR(50),
    department VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Evidence Metadata Table (cached from blockchain)
CREATE TABLE evidence_metadata (
    evidence_id VARCHAR(100) PRIMARY KEY,
    case_id VARCHAR(100) NOT NULL,
    evidence_type VARCHAR(50),
    description TEXT,
    ipfs_cid VARCHAR(255),
    file_hash VARCHAR(64),  -- SHA-256 hash
    status VARCHAR(50) CHECK (status IN ('verified', 'pending', 'tampered')),
    current_custodian UUID REFERENCES users(id),
    collected_by UUID REFERENCES users(id),
    collected_at TIMESTAMP,
    location_latitude DECIMAL(10, 8),
    location_longitude DECIMAL(11, 8),
    tags TEXT[],
    blockchain_tx_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Audit Logs Table
CREATE TABLE audit_logs (
    id SERIAL PRIMARY KEY,
    evidence_id VARCHAR(100) REFERENCES evidence_metadata(evidence_id),
    action VARCHAR(50),
    user_id UUID REFERENCES users(id),
    timestamp TIMESTAMP DEFAULT NOW(),
    details JSONB,
    blockchain_tx_id VARCHAR(255)
);

-- System Logs Table
CREATE TABLE system_logs (
    id SERIAL PRIMARY KEY,
    level VARCHAR(20) CHECK (level IN ('INFO', 'WARNING', 'ERROR')),
    message TEXT,
    context JSONB,
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Create indexes for performance
CREATE INDEX idx_evidence_case_id ON evidence_metadata(case_id);
CREATE INDEX idx_evidence_status ON evidence_metadata(status);
CREATE INDEX idx_evidence_custodian ON evidence_metadata(current_custodian);
CREATE INDEX idx_audit_evidence ON audit_logs(evidence_id);
CREATE INDEX idx_audit_timestamp ON audit_logs(timestamp);
```

**Supabase Configuration:**
```python
# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_KEY: str
    SUPABASE_SERVICE_KEY: str  # For admin operations
    
    class Config:
        env_file = ".env"

settings = Settings()
```

### Decentralized Storage: IPFS

**go-ipfs Installation:**
```bash
# Download IPFS
wget https://dist.ipfs.io/go-ipfs/v0.24.0/go-ipfs_v0.24.0_linux-amd64.tar.gz
tar -xvzf go-ipfs_v0.24.0_linux-amd64.tar.gz
cd go-ipfs
sudo bash install.sh

# Initialize IPFS
ipfs init

# Start IPFS daemon
ipfs daemon
```

**Python IPFS Client:**
```python
# app/services/ipfs.py
import ipfshttpclient
from app.config import settings

class IPFSService:
    def __init__(self):
        self.client = ipfshttpclient.connect(settings.IPFS_API_URL)
    
    def upload_file(self, file_path: str) -> str:
        """Upload file to IPFS and return CID"""
        result = self.client.add(file_path)
        return result['Hash']  # This is the CID
    
    def download_file(self, cid: str, output_path: str):
        """Download file from IPFS using CID"""
        self.client.get(cid, target=output_path)
    
    def pin_file(self, cid: str):
        """Pin file to ensure persistence"""
        self.client.pin.add(cid)
    
    def get_file_content(self, cid: str) -> bytes:
        """Retrieve file content as bytes"""
        return self.client.cat(cid)
```

**IPFS Configuration:**
```python
# In settings
IPFS_API_URL: str = "/ip4/127.0.0.1/tcp/5001"  # Local IPFS node
# Or use Infura/Pinata for hosted IPFS:
# IPFS_API_URL: str = "https://ipfs.infura.io:5001"
```

---

## 5. Blockchain Infrastructure

### Hyperledger Fabric 2.5

**Why Hyperledger Fabric:**
- Permissioned blockchain (ideal for law enforcement)
- Private data collections
- High transaction throughput
- Smart contract support (chaincode)
- Modular architecture

**Network Components:**

1. **Peer Nodes:** Maintain the ledger and execute chaincode
2. **Orderer Nodes:** Order transactions into blocks
3. **Certificate Authority (CA):** Issue X.509 certificates
4. **Membership Service Provider (MSP):** Manage identities
5. **State Database:** CouchDB or LevelDB for world state

**Network Topology:**
```
┌─────────────────────────────────────────────────────┐
│                 Hyperledger Fabric Network          │
│                                                     │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐       │
│  │  Peer 0  │   │  Peer 1  │   │  Peer 2  │       │
│  │ (Org1)   │   │ (Org1)   │   │ (Org2)   │       │
│  └────┬─────┘   └────┬─────┘   └────┬─────┘       │
│       │              │              │              │
│       └──────────────┼──────────────┘              │
│                      │                             │
│              ┌───────▼────────┐                    │
│              │   Orderer      │                    │
│              └───────┬────────┘                    │
│                      │                             │
│              ┌───────▼────────┐                    │
│              │  State DB      │                    │
│              │  (CouchDB)     │                    │
│              └────────────────┘                    │
│                                                     │
│  ┌──────────┐                                      │
│  │    CA    │  (Certificate Authority)             │
│  └──────────┘                                      │
└─────────────────────────────────────────────────────┘
```

**Chaincode (Smart Contract):**

```javascript
// chaincode/evidence/evidence.js
'use strict';

const { Contract } = require('fabric-contract-api');

class EvidenceContract extends Contract {
    
    // Initialize ledger
    async initLedger(ctx) {
        console.info('Ledger initialized');
    }

    // Register new evidence
    async registerEvidence(ctx, evidenceId, caseId, evidenceType, description, ipfsCID, fileHash, officerId, location, timestamp) {
        const evidence = {
            evidenceId,
            caseId,
            evidenceType,
            description,
            ipfsCID,
            fileHash,
            status: 'verified',
            custodian: officerId,
            collectedBy: officerId,
            collectedAt: timestamp,
            location,
            chainOfCustody: [
                {
                    action: 'collected',
                    user: officerId,
                    timestamp,
                    signature: ctx.stub.getCreator().toString('base64')
                }
            ]
        };

        await ctx.stub.putState(evidenceId, Buffer.from(JSON.stringify(evidence)));
        return JSON.stringify(evidence);
    }

    // Transfer custody
    async transferCustody(ctx, evidenceId, fromUser, toUser, reason, timestamp) {
        const evidenceBytes = await ctx.stub.getState(evidenceId);
        if (!evidenceBytes || evidenceBytes.length === 0) {
            throw new Error(`Evidence ${evidenceId} does not exist`);
        }

        const evidence = JSON.parse(evidenceBytes.toString());
        
        // Verify current custodian
        if (evidence.custodian !== fromUser) {
            throw new Error(`Unauthorized: ${fromUser} is not the current custodian`);
        }

        // Update custodian
        evidence.custodian = toUser;
        
        // Add to chain of custody
        evidence.chainOfCustody.push({
            action: 'transferred',
            from: fromUser,
            to: toUser,
            reason,
            timestamp,
            signature: ctx.stub.getCreator().toString('base64')
        });

        await ctx.stub.putState(evidenceId, Buffer.from(JSON.stringify(evidence)));
        return JSON.stringify(evidence);
    }

    // Verify evidence integrity
    async verifyIntegrity(ctx, evidenceId, currentHash) {
        const evidenceBytes = await ctx.stub.getState(evidenceId);
        if (!evidenceBytes || evidenceBytes.length === 0) {
            throw new Error(`Evidence ${evidenceId} does not exist`);
        }

        const evidence = JSON.parse(evidenceBytes.toString());
        
        // Compare hashes
        const isValid = evidence.fileHash === currentHash;
        
        // Log verification event
        evidence.chainOfCustody.push({
            action: 'verified',
            user: ctx.stub.getCreator().toString('base64'),
            timestamp: new Date().toISOString(),
            result: isValid ? 'passed' : 'failed'
        });

        // Update status if tampered
        if (!isValid) {
            evidence.status = 'tampered';
        }

        await ctx.stub.putState(evidenceId, Buffer.from(JSON.stringify(evidence)));
        
        return JSON.stringify({ isValid, evidence });
    }

    // Get evidence history
    async getEvidenceHistory(ctx, evidenceId) {
        const iterator = await ctx.stub.getHistoryForKey(evidenceId);
        const history = [];

        while (true) {
            const result = await iterator.next();
            if (result.value && result.value.value.toString()) {
                const record = {
                    txId: result.value.txId,
                    timestamp: result.value.timestamp,
                    isDelete: result.value.isDelete,
                    value: JSON.parse(result.value.value.toString('utf8'))
                };
                history.push(record);
            }

            if (result.done) {
                await iterator.close();
                return JSON.stringify(history);
            }
        }
    }

    // Query evidence by case ID
    async queryEvidenceByCase(ctx, caseId) {
        const queryString = {
            selector: {
                caseId: caseId
            }
        };

        const iterator = await ctx.stub.getQueryResult(JSON.stringify(queryString));
        const results = [];

        while (true) {
            const result = await iterator.next();
            if (result.value && result.value.value.toString()) {
                results.push(JSON.parse(result.value.value.toString('utf8')));
            }

            if (result.done) {
                await iterator.close();
                return JSON.stringify(results);
            }
        }
    }
}

module.exports = EvidenceContract;
```

**Fabric Gateway (Python Integration):**

```python
# app/services/blockchain.py
import json
import hashlib
from pathlib import Path
from grpc import insecure_channel
from fabric_gateway import Gateway, Identity, Signer, hash_sha256

class FabricService:
    def __init__(self):
        # Load identity credentials
        cert_path = Path(settings.FABRIC_CERT_PATH)
        key_path = Path(settings.FABRIC_KEY_PATH)
        
        self.identity = Identity(
            msp_id=settings.FABRIC_MSP_ID,
            certificate=cert_path.read_bytes()
        )
        
        self.signer = Signer(
            private_key=key_path.read_bytes()
        )
        
        # Create gRPC channel to peer
        self.channel = insecure_channel(settings.FABRIC_PEER_ENDPOINT)
        
        # Create gateway connection
        self.gateway = Gateway(
            self.channel,
            self.identity,
            self.signer,
            hash=hash_sha256
        )
        
        # Get network and contract
        self.network = self.gateway.get_network(settings.FABRIC_CHANNEL_NAME)
        self.contract = self.network.get_contract(settings.FABRIC_CHAINCODE_NAME)
    
    async def register_evidence(self, evidence_data: dict) -> dict:
        """Register new evidence on blockchain"""
        result = await self.contract.submit_async(
            'registerEvidence',
            evidence_data['evidenceId'],
            evidence_data['caseId'],
            evidence_data['evidenceType'],
            evidence_data['description'],
            evidence_data['ipfsCID'],
            evidence_data['fileHash'],
            evidence_data['officerId'],
            json.dumps(evidence_data['location']),
            evidence_data['timestamp']
        )
        return json.loads(result.decode('utf-8'))
    
    async def transfer_custody(self, evidence_id: str, from_user: str, to_user: str, reason: str) -> dict:
        """Transfer evidence custody"""
        timestamp = datetime.utcnow().isoformat()
        result = await self.contract.submit_async(
            'transferCustody',
            evidence_id,
            from_user,
            to_user,
            reason,
            timestamp
        )
        return json.loads(result.decode('utf-8'))
    
    async def verify_integrity(self, evidence_id: str, current_hash: str) -> dict:
        """Verify evidence file integrity"""
        result = await self.contract.evaluate_async(
            'verifyIntegrity',
            evidence_id,
            current_hash
        )
        return json.loads(result.decode('utf-8'))
    
    async def get_evidence_history(self, evidence_id: str) -> list:
        """Get complete chain of custody history"""
        result = await self.contract.evaluate_async(
            'getEvidenceHistory',
            evidence_id
        )
        return json.loads(result.decode('utf-8'))
```

**Fabric Network Setup (Docker Compose):**

```yaml
# docker-compose-fabric.yml
version: '3.7'

networks:
  evidence-network:
    name: evidence-network

services:
  # Certificate Authority
  ca.org1.evidence.com:
    image: hyperledger/fabric-ca:1.5
    environment:
      - FABRIC_CA_HOME=/etc/hyperledger/fabric-ca-server
      - FABRIC_CA_SERVER_CA_NAME=ca-org1
      - FABRIC_CA_SERVER_PORT=7054
    ports:
      - "7054:7054"
    networks:
      - evidence-network

  # Orderer
  orderer.evidence.com:
    image: hyperledger/fabric-orderer:2.5
    environment:
      - ORDERER_GENERAL_LOGLEVEL=INFO
      - ORDERER_GENERAL_LISTENADDRESS=0.0.0.0
      - ORDERER_GENERAL_BOOTSTRAPMETHOD=file
      - ORDERER_GENERAL_BOOTSTRAPFILE=/etc/hyperledger/configtx/genesis.block
      - ORDERER_GENERAL_LOCALMSPID=OrdererMSP
    ports:
      - "7050:7050"
    networks:
      - evidence-network

  # Peer 0 - Org1
  peer0.org1.evidence.com:
    image: hyperledger/fabric-peer:2.5
    environment:
      - CORE_PEER_ID=peer0.org1.evidence.com
      - CORE_PEER_ADDRESS=peer0.org1.evidence.com:7051
      - CORE_PEER_LOCALMSPID=Org1MSP
      - CORE_PEER_GOSSIP_EXTERNALENDPOINT=peer0.org1.evidence.com:7051
      - CORE_LEDGER_STATE_STATEDATABASE=CouchDB
      - CORE_LEDGER_STATE_COUCHDBCONFIG_COUCHDBADDRESS=couchdb0:5984
    ports:
      - "7051:7051"
    networks:
      - evidence-network

  # CouchDB for Peer0
  couchdb0:
    image: couchdb:3.3
    environment:
      - COUCHDB_USER=admin
      - COUCHDB_PASSWORD=adminpw
    ports:
      - "5984:5984"
    networks:
      - evidence-network
```

---

## 6. Authentication & Security

### Multi-Layer Authentication

**Layer 1: Supabase Auth (User Management)**
```python
# app/services/auth.py
from supabase import Client
from app.config import settings

class AuthService:
    def __init__(self, supabase: Client):
        self.supabase = supabase
    
    async def sign_up(self, email: str, password: str, metadata: dict):
        """Register new user"""
        result = self.supabase.auth.sign_up({
            'email': email,
            'password': password,
            'options': {
                'data': metadata  # role, badge_number, department
            }
        })
        return result
    
    async def sign_in(self, email: str, password: str):
        """Authenticate user and return JWT"""
        result = self.supabase.auth.sign_in_with_password({
            'email': email,
            'password': password
        })
        return result  # Contains access_token and refresh_token
```

**Layer 2: JWT (API Authentication)**
```python
# app/utils/security.py
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm="HS256")
    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=["HS256"])
        return payload
    except JWTError:
        return None

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

**Layer 3: X.509 Certificates (Blockchain Identity)**
```python
# app/services/fabric_identity.py
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa

class FabricIdentityService:
    def generate_key_pair(self):
        """Generate RSA key pair for X.509 certificate"""
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        return private_key
    
    def create_certificate_request(self, user_info: dict, private_key):
        """Create X.509 certificate signing request (CSR)"""
        subject = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
            x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, user_info['state']),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, user_info['department']),
            x509.NameAttribute(NameOID.COMMON_NAME, user_info['email']),
        ])
        
        csr = x509.CertificateSigningRequestBuilder().subject_name(
            subject
        ).sign(private_key, hashes.SHA256())
        
        return csr
```

**Authentication Middleware:**
```python
# app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.utils.security import verify_token

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return payload

async def require_role(required_roles: list):
    def role_checker(current_user: dict = Depends(get_current_user)):
        if current_user['role'] not in required_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    return role_checker
```

**Usage in Endpoints:**
```python
# app/api/v1/evidence.py
from fastapi import APIRouter, Depends
from app.dependencies import get_current_user, require_role

router = APIRouter()

@router.post("/register")
async def register_evidence(
    evidence_data: EvidenceCreate,
    current_user: dict = Depends(require_role(['officer', 'custodian']))
):
    # Only officers and custodians can register evidence
    pass

@router.post("/transfer")
async def transfer_custody(
    transfer_data: CustodyTransfer,
    current_user: dict = Depends(get_current_user)
):
    # Any authenticated user can request transfer (validation in business logic)
    pass
```

---

## 7. AI & ML Services

### OCR for Evidence Documents

**EasyOCR Integration:**
```python
# app/services/ocr.py
import easyocr
from PIL import Image
import io

class OCRService:
    def __init__(self):
        # Initialize EasyOCR reader (English language)
        self.reader = easyocr.Reader(['en'], gpu=False)  # Set gpu=True if available
    
    async def extract_text_from_image(self, image_bytes: bytes) -> dict:
        """Extract text from image evidence"""
        # Convert bytes to PIL Image
        image = Image.open(io.BytesIO(image_bytes))
        
        # Perform OCR
        results = self.reader.readtext(image)
        
        # Format results
        extracted_data = {
            'text': ' '.join([detection[1] for detection in results]),
            'confidence': sum([detection[2] for detection in results]) / len(results) if results else 0,
            'detections': [
                {
                    'bbox': detection[0],
                    'text': detection[1],
                    'confidence': detection[2]
                }
                for detection in results
            ]
        }
        
        return extracted_data
```

**Tesseract Alternative:**
```python
import pytesseract
from PIL import Image

class TesseractOCR:
    async def extract_text(self, image_path: str) -> str:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        return text
```

### AI Investigation Assistant (LangGraph)

**LangGraph Integration:**
```python
# app/services/ai_assistant.py
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

class InvestigationAssistant:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4", temperature=0.2)
        self.graph = self._create_workflow()
    
    def _create_workflow(self):
        workflow = StateGraph()
        
        # Define states
        workflow.add_node("analyze_case", self.analyze_case)
        workflow.add_node("detect_anomalies", self.detect_anomalies)
        workflow.add_node("summarize", self.summarize_findings)
        
        # Define edges
        workflow.set_entry_point("analyze_case")
        workflow.add_edge("analyze_case", "detect_anomalies")
        workflow.add_edge("detect_anomalies", "summarize")
        workflow.add_edge("summarize", END)
        
        return workflow.compile()
    
    async def analyze_case(self, state: dict) -> dict:
        """Analyze case evidence and chain of custody"""
        prompt = ChatPromptTemplate.from_template(
            """
            Analyze the following case evidence and chain of custody:
            
            Case ID: {case_id}
            Evidence Items: {evidence_count}
            Chain of Custody Events: {custody_events}
            
            Provide a summary of:
            1. Evidence completeness
            2. Potential gaps in documentation
            3. Recommended next steps
            """
        )
        
        # Implementation...
        return state
    
    async def detect_anomalies(self, state: dict) -> dict:
        """Detect anomalies in evidence handling"""
        # Check for:
        # - Unusual time gaps between custody transfers
        # - Evidence accessed outside normal hours
        # - Multiple failed verification attempts
        return state
    
    async def summarize_findings(self, state: dict) -> dict:
        """Generate final summary report"""
        return state
    
    async def run_analysis(self, case_id: str, evidence_data: list) -> dict:
        """Run full analysis workflow"""
        initial_state = {
            'case_id': case_id,
            'evidence_data': evidence_data
        }
        result = await self.graph.ainvoke(initial_state)
        return result
```

---

## 8. DevOps & Hosting

### Frontend Deployment: Vercel

**vercel.json:**
```json
{
  "buildCommand": "npm run build",
  "outputDirectory": ".next",
  "devCommand": "npm run dev",
  "framework": "nextjs",
  "env": {
    "NEXT_PUBLIC_API_URL": "@api-url",
    "NEXT_PUBLIC_SUPABASE_URL": "@supabase-url",
    "NEXT_PUBLIC_SUPABASE_ANON_KEY": "@supabase-anon-key"
  }
}
```

**Deployment Steps:**
```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
vercel --prod
```

### Backend Deployment: Render

**render.yaml:**
```yaml
services:
  - type: web
    name: evidence-api
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "uvicorn app.main:app --host 0.0.0.0 --port $PORT"
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: SUPABASE_URL
        sync: false
      - key: SUPABASE_KEY
        sync: false
      - key: JWT_SECRET_KEY
        generateValue: true
      - key: FABRIC_PEER_ENDPOINT
        sync: false
```

### Blockchain Deployment: Docker

**Dockerfile for Fabric Nodes:**
```dockerfile
FROM hyperledger/fabric-peer:2.5

# Copy configuration files
COPY config/ /etc/hyperledger/fabric/

# Copy chaincode
COPY chaincode/ /opt/gopath/src/github.com/chaincode/

# Expose peer ports
EXPOSE 7051 7053

CMD ["peer", "node", "start"]
```

**Docker Compose for Full Stack:**
```yaml
version: '3.8'

services:
  # Frontend (Next.js)
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000
    depends_on:
      - backend

  # Backend (FastAPI)
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - SUPABASE_URL=${SUPABASE_URL}
      - SUPABASE_KEY=${SUPABASE_KEY}
      - FABRIC_PEER_ENDPOINT=peer0.org1.evidence.com:7051
    depends_on:
      - peer0
      - ipfs

  # IPFS Node
  ipfs:
    image: ipfs/go-ipfs:latest
    ports:
      - "4001:4001"  # Swarm
      - "5001:5001"  # API
      - "8080:8080"  # Gateway
    volumes:
      - ipfs-data:/data/ipfs

  # Hyperledger Fabric Components
  peer0:
    image: hyperledger/fabric-peer:2.5
    environment:
      - CORE_PEER_ID=peer0.org1.evidence.com
      - CORE_PEER_ADDRESS=peer0.org1.evidence.com:7051
    ports:
      - "7051:7051"
    volumes:
      - peer0-data:/var/hyperledger/production

volumes:
  ipfs-data:
  peer0-data:
```

### CI/CD Pipeline (GitHub Actions)

**.github/workflows/deploy.yml:**
```yaml
name: Deploy Evidence System

on:
  push:
    branches: [main]

jobs:
  test-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      - name: Run tests
        run: |
          cd backend
          pytest

  test-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      - name: Install dependencies
        run: |
          cd frontend
          npm ci
      - name: Run tests
        run: |
          cd frontend
          npm test

  deploy-backend:
    needs: [test-backend]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Render
        run: |
          curl -X POST ${{ secrets.RENDER_DEPLOY_HOOK }}

  deploy-frontend:
    needs: [test-frontend]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Vercel
        run: |
          npm install -g vercel
          vercel --prod --token=${{ secrets.VERCEL_TOKEN }}
```

---

## 9. Development Tools

### Code Quality

**ESLint (Frontend):**
```json
// .eslintrc.json
{
  "extends": [
    "next/core-web-vitals",
    "plugin:@typescript-eslint/recommended",
    "prettier"
  ],
  "rules": {
    "no-console": "warn",
    "prefer-const": "error"
  }
}
```

**Pylint/Flake8 (Backend):**
```ini
# .flake8
[flake8]
max-line-length = 100
exclude = .git,__pycache__,venv
ignore = E203, W503
```

**Prettier (Code Formatting):**
```json
// .prettierrc
{
  "semi": true,
  "trailingComma": "es5",
  "singleQuote": true,
  "printWidth": 100,
  "tabWidth": 2
}
```

### Testing Tools

**Frontend:**
- **Jest:** Unit testing
- **React Testing Library:** Component testing
- **Cypress:** E2E testing

**Backend:**
- **pytest:** Unit and integration testing
- **httpx:** Async HTTP testing
- **pytest-cov:** Code coverage

### Version Control

```bash
# .gitignore
# Frontend
frontend/node_modules/
frontend/.next/
frontend/.env.local

# Backend
backend/__pycache__/
backend/venv/
backend/.env

# Blockchain
fabric-network/crypto-config/
fabric-network/channel-artifacts/

# IPFS
.ipfs/
```

---

## 10. Package Dependencies

### Frontend (package.json)

```json
{
  "name": "crime-evidence-frontend",
  "version": "1.0.0",
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "test": "jest",
    "test:watch": "jest --watch"
  },
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "tailwindcss": "^3.4.0",
    "zustand": "^4.5.0",
    "axios": "^1.6.0",
    "@tanstack/react-query": "^5.0.0",
    "react-hook-form": "^7.50.0",
    "zod": "^3.22.0",
    "lucide-react": "^0.300.0",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-select": "^2.0.0",
    "@radix-ui/react-checkbox": "^1.0.4",
    "recharts": "^2.10.0",
    "date-fns": "^3.0.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0",
    "@supabase/supabase-js": "^2.39.0"
  },
  "devDependencies": {
    "typescript": "^5.3.0",
    "@types/react": "^18.2.0",
    "@types/node": "^20.10.0",
    "eslint": "^8.56.0",
    "eslint-config-next": "^14.2.0",
    "prettier": "^3.1.0",
    "prettier-plugin-tailwindcss": "^0.5.0",
    "@testing-library/react": "^14.1.0",
    "@testing-library/jest-dom": "^6.1.0",
    "jest": "^29.7.0",
    "jest-environment-jsdom": "^29.7.0"
  }
}
```

### Backend (requirements.txt)

```txt
# Core Framework
fastapi==0.110.0
uvicorn[standard]==0.27.0
pydantic==2.6.0
pydantic-settings==2.1.0

# Database
supabase==2.3.0
psycopg2-binary==2.9.9
sqlalchemy==2.0.25

# Authentication & Security
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
cryptography==41.0.7

# Blockchain
# fabric-sdk-py==0.9.0  # Install from GitHub if not on PyPI
grpcio==1.60.0
protobuf==4.25.0

# IPFS
ipfshttpclient==0.8.0a2

# AI/ML
easyocr==1.7.0
pytesseract==0.3.10
Pillow==10.2.0
# langchain==0.1.0
# langgraph==0.0.20

# Utilities
python-dotenv==1.0.0
httpx==0.26.0
aiofiles==23.2.1
python-dateutil==2.8.2

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3
pytest-cov==4.1.0
httpx==0.26.0

# Logging & Monitoring
loguru==0.7.2
```

---

## 11. Environment Configuration

### Frontend (.env.local)

```bash
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_VERSION=v1

# Supabase
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key

# Feature Flags
NEXT_PUBLIC_ENABLE_OCR=true
NEXT_PUBLIC_ENABLE_AI_ASSISTANT=false

# Environment
NEXT_PUBLIC_ENV=development
```

### Backend (.env)

```bash
# Application
APP_NAME=Crime Evidence Management API
APP_ENV=development
DEBUG=True

# API
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=True

# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-service-key
SUPABASE_SERVICE_KEY=your-service-role-key

# JWT
JWT_SECRET_KEY=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# Hyperledger Fabric
FABRIC_PEER_ENDPOINT=localhost:7051
FABRIC_ORDERER_ENDPOINT=localhost:7050
FABRIC_CA_ENDPOINT=localhost:7054
FABRIC_CHANNEL_NAME=evidence-channel
FABRIC_CHAINCODE_NAME=evidence-contract
FABRIC_MSP_ID=Org1MSP
FABRIC_CERT_PATH=/path/to/cert.pem
FABRIC_KEY_PATH=/path/to/key.pem

# IPFS
IPFS_API_URL=/ip4/127.0.0.1/tcp/5001
IPFS_GATEWAY_URL=http://localhost:8080

# CORS
ALLOWED_ORIGINS=http://localhost:3000,https://yourdomain.com

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# AI Services
OPENAI_API_KEY=your-openai-key
ENABLE_OCR=true
ENABLE_AI_ASSISTANT=false
```

---

## 12. Setup Instructions

### Prerequisites

- **Node.js:** 18.x or higher
- **Python:** 3.11 or higher
- **Docker:** 20.x or higher
- **Docker Compose:** 2.x or higher
- **IPFS:** go-ipfs 0.24.0 or higher
- **Git:** For version control

### Step 1: Clone Repository

```bash
git clone https://github.com/your-org/crime-evidence-system.git
cd crime-evidence-system
```

### Step 2: Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env.local

# Update .env.local with your values

# Run development server
npm run dev

# Open http://localhost:3000
```

### Step 3: Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Update .env with your values

# Run migrations (if using SQLAlchemy)
alembic upgrade head

# Run development server
uvicorn app.main:app --reload

# Open http://localhost:8000/api/docs
```

### Step 4: IPFS Setup

```bash
# Download and install IPFS
wget https://dist.ipfs.io/go-ipfs/v0.24.0/go-ipfs_v0.24.0_linux-amd64.tar.gz
tar -xvzf go-ipfs_v0.24.0_linux-amd64.tar.gz
cd go-ipfs
sudo bash install.sh

# Initialize IPFS
ipfs init

# Start IPFS daemon
ipfs daemon

# IPFS API available at: http://localhost:5001
```

### Step 5: Hyperledger Fabric Setup

```bash
cd fabric-network

# Install Fabric binaries
curl -sSL https://bit.ly/2ysbOFE | bash -s -- 2.5.0 1.5.5

# Generate crypto materials
./scripts/generate-crypto.sh

# Start network
./scripts/start-network.sh

# Create channel
./scripts/create-channel.sh

# Deploy chaincode
./scripts/deploy-chaincode.sh
```

### Step 6: Supabase Setup

```bash
# Option 1: Use Supabase Cloud (Recommended)
# 1. Create account at https://supabase.com
# 2. Create new project
# 3. Copy URL and anon key to .env files
# 4. Run SQL migrations from /database/schema.sql

# Option 2: Self-hosted Supabase (Advanced)
git clone https://github.com/supabase/supabase
cd supabase/docker
cp .env.example .env
docker-compose up -d
```

### Step 7: Run Full Stack (Docker Compose)

```bash
# From project root
docker-compose up -d

# Services will be available at:
# - Frontend: http://localhost:3000
# - Backend: http://localhost:8000
# - IPFS: http://localhost:5001
# - Fabric Peer: localhost:7051
```

---

## 13. API Documentation

### Base URL

```
Development: http://localhost:8000/api/v1
Production: https://api.evidence-system.com/api/v1
```

### Authentication

All endpoints (except login/signup) require JWT Bearer token:

```
Authorization: Bearer <your_access_token>
```

### Key Endpoints

#### Authentication

```http
POST /api/v1/auth/signup
POST /api/v1/auth/login
POST /api/v1/auth/refresh
POST /api/v1/auth/logout
```

#### Evidence Management

```http
GET    /api/v1/evidence                  # List all evidence
POST   /api/v1/evidence                  # Register new evidence
GET    /api/v1/evidence/{evidence_id}    # Get evidence details
PUT    /api/v1/evidence/{evidence_id}    # Update evidence
DELETE /api/v1/evidence/{evidence_id}    # Delete evidence
```

#### Chain of Custody

```http
POST   /api/v1/custody/transfer          # Transfer custody
GET    /api/v1/custody/history/{evidence_id}  # Get custody history
POST   /api/v1/custody/approve/{transfer_id}  # Approve transfer
```

#### Blockchain Operations

```http
POST   /api/v1/blockchain/verify/{evidence_id}  # Verify integrity
GET    /api/v1/blockchain/transaction/{tx_id}   # Get transaction details
```

#### IPFS Operations

```http
POST   /api/v1/ipfs/upload               # Upload file to IPFS
GET    /api/v1/ipfs/download/{cid}       # Download file from IPFS
```

### Interactive Documentation

- **Swagger UI:** http://localhost:8000/api/docs
- **ReDoc:** http://localhost:8000/api/redoc

---

## 14. Performance & Monitoring

### Performance Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| API Response Time | < 500ms | 95th percentile |
| Evidence Registration | < 2 seconds | End-to-end |
| Blockchain Transaction | < 5 seconds | Confirmation time |
| IPFS Upload (100MB) | < 30 seconds | Average time |
| Concurrent Users | 1,000+ | Load testing |
| Uptime | 99.9% | Monthly |

### Monitoring Stack

**Backend Monitoring:**
- **Prometheus:** Metrics collection
- **Grafana:** Visualization dashboards
- **Sentry:** Error tracking

**Example Prometheus Metrics:**
```python
from prometheus_client import Counter, Histogram
from prometheus_fastapi_instrumentator import Instrumentator

# Initialize instrumentator
Instrumentator().instrument(app).expose(app)

# Custom metrics
evidence_registered = Counter('evidence_registered_total', 'Total evidence registered')
blockchain_tx_duration = Histogram('blockchain_tx_duration_seconds', 'Blockchain transaction duration')
```

**Frontend Monitoring:**
- **Vercel Analytics:** Performance tracking
- **Sentry:** Error tracking

### Logging

```python
# app/utils/logger.py
from loguru import logger
import sys

# Configure logger
logger.remove()
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO"
)
logger.add(
    "logs/app.log",
    rotation="500 MB",
    retention="10 days",
    compression="zip",
    level="DEBUG"
)

# Usage
logger.info("Evidence registered successfully")
logger.error("Blockchain transaction failed", exc_info=True)
```

---

## Appendix A: Troubleshooting

### Common Issues

**Issue: Fabric peer won't start**
```bash
# Check Docker logs
docker logs peer0.org1.evidence.com

# Regenerate crypto materials
cd fabric-network
./scripts/cleanup.sh
./scripts/generate-crypto.sh
```

**Issue: IPFS connection refused**
```bash
# Check if IPFS daemon is running
ipfs id

# Restart daemon
ipfs daemon
```

**Issue: Supabase connection error**
```bash
# Verify credentials in .env
echo $SUPABASE_URL
echo $SUPABASE_KEY

# Test connection
curl $SUPABASE_URL/rest/v1/
```

---

## Appendix B: Deployment Checklist

- [ ] Environment variables configured for production
- [ ] JWT secret keys rotated
- [ ] Database migrations applied
- [ ] Blockchain network started and healthy
- [ ] IPFS nodes configured with replication
- [ ] SSL/TLS certificates installed
- [ ] CORS origins restricted
- [ ] Rate limiting enabled
- [ ] Monitoring dashboards configured
- [ ] Backup strategy implemented
- [ ] Incident response plan documented

---

## Appendix C: Resources

### Documentation
- **FastAPI:** https://fastapi.tiangolo.com
- **Next.js:** https://nextjs.org/docs
- **Hyperledger Fabric:** https://hyperledger-fabric.readthedocs.io
- **IPFS:** https://docs.ipfs.io
- **Supabase:** https://supabase.com/docs

### Community
- **GitHub:** https://github.com/your-org/crime-evidence-system
- **Discord:** https://discord.gg/your-server
- **Stack Overflow:** Tag `crime-evidence-system`

---

**End of Tech Stack Documentation**
