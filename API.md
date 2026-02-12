# API Documentation - English Learning Agent

## Base URL
- **Development**: `http://localhost:8000/api`
- **Interactive Docs**: `http://localhost:8000/docs`

## Authentication
No authentication required. Users are identified by username.

## Endpoints

### Users

#### Create or Get User
```http
POST /api/users
Content-Type: application/json

{
  "username": "john_doe"
}
```

**Response (201 Created or 200 OK)**
```json
{
  "id": 1,
  "username": "john_doe",
  "created_at": "2024-02-11T10:30:00+00:00"
}
```

#### Get User Details
```http
GET /api/users/{user_id}
```

**Response (200 OK)**
```json
{
  "id": 1,
  "username": "john_doe",
  "created_at": "2024-02-11T10:30:00+00:00"
}
```

### Practice

#### Generate Chinese Sentence
```http
POST /api/practice/generate
Content-Type: application/json

{
  "user_id": 1
}
```

**Response (200 OK)**
```json
{
  "chinese_sentence": "我今天去了公园散步。"
}
```

#### Evaluate Translation
```http
POST /api/practice/evaluate
Content-Type: application/json

{
  "user_id": 1,
  "chinese_sentence": "我今天去了公园散步。",
  "user_english": "I went to the park today."
}
```

**Response (200 OK)**
```json
{
  "total_score": 85,
  "scores": {
    "grammar": 18,
    "vocabulary": 17,
    "accuracy": 18,
    "fluency": 16,
    "completeness": 16
  },
  "errors": [
    {
      "type": "word_order",
      "description": "The natural English word order is 'I went to the park today' rather than 'Today I went to the park'."
    }
  ],
  "suggestions": [
    "Consider using 'I took a walk in the park today' for a more natural expression.",
    "The phrase 'went...for a walk' is more idiomatic than just 'went'."
  ],
  "better_english": "I went for a walk in the park today."
}
```

### Statistics

#### Get User Statistics
```http
GET /api/statistics/{user_id}?period=all
```

**Query Parameters**
- `period` (optional): `all`, `month`, or `week` (default: `all`)

**Response (200 OK)**
```json
{
  "total_practices": 15,
  "average_score": 82.33,
  "error_trends": [
    {
      "error_type": "preposition",
      "count": 8,
      "percentage": 34.78
    },
    {
      "error_type": "tense",
      "count": 5,
      "percentage": 21.74
    }
  ],
  "score_trends": [
    {
      "date": "2024-02-10",
      "average_score": 80.5
    },
    {
      "date": "2024-02-11",
      "average_score": 85.0
    }
  ]
}
```

### Health Check

#### Server Status
```http
GET /api/health
```

**Response (200 OK)**
```json
{
  "status": "healthy"
}
```

## Error Responses

### 404 Not Found
```json
{
  "detail": "User not found"
}
```

### 422 Unprocessable Entity
```json
{
  "detail": [
    {
      "loc": ["body", "username"],
      "msg": "ensure this value has at least 1 characters",
      "type": "value_error.any_str.min_length"
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## Data Models

### User
```typescript
{
  id: number,
  username: string,
  created_at: ISO 8601 timestamp
}
```

### Evaluation Response
```typescript
{
  total_score: number (0-100),
  scores: {
    grammar: number (0-20),
    vocabulary: number (0-20),
    accuracy: number (0-20),
    fluency: number (0-20),
    completeness: number (0-20)
  },
  errors: Array<{
    type: string,
    description: string
  }>,
  suggestions: string[],
  better_english: string
}
```

### Statistics
```typescript
{
  total_practices: number,
  average_score: number,
  error_trends: Array<{
    error_type: string,
    count: number,
    percentage: number
  }>,
  score_trends: Array<{
    date: string (YYYY-MM-DD),
    average_score: number
  }>
}
```

## Usage Examples

### JavaScript/TypeScript (Frontend)
```typescript
// Create user
const response = await fetch('http://localhost:8000/api/users', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ username: 'john_doe' })
});
const user = await response.json();

// Generate sentence
const sentenceRes = await fetch('http://localhost:8000/api/practice/generate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ user_id: user.id })
});
const { chinese_sentence } = await sentenceRes.json();

// Evaluate translation
const evalRes = await fetch('http://localhost:8000/api/practice/evaluate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    user_id: user.id,
    chinese_sentence: chinese_sentence,
    user_english: "I went to the park today."
  })
});
const evaluation = await evalRes.json();

// Get statistics
const statsRes = await fetch(`http://localhost:8000/api/statistics/${user.id}?period=week`);
const statistics = await statsRes.json();
```

### cURL Examples

```bash
# Create user
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe"}'

# Generate sentence
curl -X POST http://localhost:8000/api/practice/generate \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'

# Evaluate translation
curl -X POST http://localhost:8000/api/practice/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "chinese_sentence": "我今天去了公园散步。",
    "user_english": "I went to the park today."
  }'

# Get statistics
curl "http://localhost:8000/api/statistics/1?period=week"

# Health check
curl http://localhost:8000/api/health
```

## Rate Limiting
Currently no rate limiting is implemented. For production, consider adding rate limiting middleware.

## CORS
CORS is enabled for all origins (`*`). For production, restrict to specific origins.

## Versioning
API is currently on version 1.0. Future versions may use URL versioning (e.g., `/api/v2/...`).
