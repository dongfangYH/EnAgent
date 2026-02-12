# Deployment Checklist & Production Guide

## Pre-Deployment Checklist

### 🔐 Security
- [ ] Change PostgreSQL default credentials
  ```bash
  # In docker-compose.yml
  POSTGRES_USER: your_secure_user
  POSTGRES_PASSWORD: your_secure_password
  ```

- [ ] Configure CORS for production
  ```python
  # In backend/main.py
  allow_origins=["https://yourdomain.com"]
  ```

- [ ] Set up proper OpenAI API key
  ```bash
  # In backend/.env
  OPENAI_API_KEY=sk-your-production-key
  ```

- [ ] Disable debug mode
  ```python
  # In backend/main.py
  if __name__ == "__main__":
      uvicorn.run(app, host="0.0.0.0", port=8000)
  ```

### 📊 Database
- [ ] Verify pgvector installation
  ```bash
  docker exec english_agent_db psql -U user -d english_agent -c "CREATE EXTENSION IF NOT EXISTS vector;"
  ```

- [ ] Test database backups
  ```bash
  docker exec english_agent_db pg_dump -U user english_agent > backup.sql
  ```

- [ ] Set up database retention policies
  ```sql
  -- Example: Archive practices older than 1 year
  DELETE FROM practices WHERE created_at < NOW() - INTERVAL '1 year';
  ```

### 🚀 Deployment
- [ ] Test full deployment locally
  ```bash
  docker-compose up --build
  ```

- [ ] Verify health checks
  ```bash
  curl http://localhost:8000/api/health
  ```

- [ ] Test API endpoints
  ```bash
  # See API.md for test commands
  ```

- [ ] Test user workflow
  1. Create user
  2. Generate sentence
  3. Evaluate translation
  4. View statistics

### 📦 Dependencies
- [ ] All Python packages pinned to specific versions in `requirements.txt`
- [ ] All Node.js packages pinned in `package-lock.json`
- [ ] Docker images use specific base image versions

### 📝 Documentation
- [ ] README.md updated with deployment information
- [ ] API documentation current
- [ ] Runbooks created for common issues
- [ ] Disaster recovery plan documented

## Deployment Steps

### 1. Prepare Server
```bash
# Install Docker and Docker Compose
curl -sSL https://get.docker.com | sh
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

# Create application directory
mkdir -p /opt/english-agent
cd /opt/english-agent
```

### 2. Deploy Application
```bash
# Copy files
git clone <repository> .
# or
scp -r /home/ryan/workspace/EnAgent/* user@server:/opt/english-agent/

# Set up environment
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Edit configuration
nano backend/.env
# Add: OPENAI_API_KEY=sk-...
```

### 3. Start Services
```bash
# Build and start
docker-compose up -d --build

# Verify services
docker-compose ps
docker-compose logs -f

# Check health
curl http://localhost:8000/api/health
```

### 4. Configure Reverse Proxy (Nginx Example)
```nginx
upstream backend {
    server 127.0.0.1:8000;
}

upstream frontend {
    server 127.0.0.1:3000;
}

server {
    listen 80;
    server_name yourdomain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    # SSL certificates
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Frontend
    location / {
        proxy_pass http://frontend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # Backend API
    location /api/ {
        proxy_pass http://backend/api/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Post-Deployment Verification

### 🔍 Health Checks
```bash
# Check all services running
docker-compose ps

# Backend API
curl https://yourdomain.com/api/health

# Database connection
docker exec english_agent_db psql -U user -d english_agent -c "SELECT COUNT(*) FROM users;"
```

### 📊 Monitoring Setup

#### Log Monitoring
```bash
# View application logs
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres

# Log aggregation (optional)
# Set up ELK stack or similar
```

#### Performance Monitoring
```bash
# Monitor Docker resources
docker stats

# Monitor database
docker exec english_agent_db psql -U user -d english_agent -c "\l"
```

#### Uptime Monitoring
```bash
# Set up health check monitoring
# Example: Uptime Robot, Pingdom, or similar service
*/5 * * * * curl -f https://yourdomain.com/api/health || alert
```

## Maintenance Tasks

### Daily
- [ ] Check error logs
- [ ] Monitor API response times
- [ ] Verify database connectivity

### Weekly
- [ ] Review user statistics
- [ ] Check disk space
- [ ] Verify backups

### Monthly
- [ ] Database optimization
  ```bash
  docker exec english_agent_db psql -U user -d english_agent -c "VACUUM ANALYZE;"
  ```
- [ ] Review and rotate logs
- [ ] Update dependencies (if needed)
- [ ] Security audit

### Quarterly
- [ ] Full backup test
- [ ] Disaster recovery drill
- [ ] Capacity planning review

## Backup & Recovery

### Database Backup
```bash
# Create backup
docker exec english_agent_db pg_dump -U user english_agent > english_agent_$(date +%Y%m%d).sql

# Automated daily backup
0 2 * * * docker exec english_agent_db pg_dump -U user english_agent > /backups/english_agent_$(date +\%Y\%m\%d).sql
```

### Restore from Backup
```bash
# Restore database
docker exec -i english_agent_db psql -U user english_agent < english_agent_20240211.sql

# Or restore to new database
docker exec -i english_agent_db psql -U user < english_agent_20240211.sql
```

### Data Export
```bash
# Export user data
docker exec english_agent_db psql -U user -d english_agent -c \
  "COPY (SELECT u.username, COUNT(p.id) as practices, AVG(p.total_score) as avg_score
   FROM users u LEFT JOIN practices p ON u.id = p.user_id
   GROUP BY u.id) TO STDOUT WITH CSV HEADER" > user_stats.csv
```

## Scaling Considerations

### Horizontal Scaling
1. Deploy multiple backend instances with load balancer
2. Configure database connection pooling
3. Set up caching layer (Redis)

### Vertical Scaling
1. Increase Docker container resource limits
2. Upgrade database instance size
3. Optimize slow queries

### Database Optimization
```sql
-- Analyze query performance
EXPLAIN ANALYZE SELECT * FROM practices WHERE user_id = 1;

-- Add additional indexes if needed
CREATE INDEX idx_practices_score ON practices(total_score);
```

## Rollback Procedure

If issues arise after deployment:

```bash
# 1. Stop current version
docker-compose down

# 2. Restore previous docker images
docker-compose build --no-cache

# 3. Or restore from backup
docker-compose up -d
docker exec -i english_agent_db psql -U user english_agent < backup.sql

# 4. Verify services
docker-compose ps
curl https://yourdomain.com/api/health
```

## Production Environment Variables

### backend/.env
```
DATABASE_URL=postgresql://secure_user:secure_password@postgres:5432/english_agent
OPENAI_API_KEY=sk-production-key-here
LOG_LEVEL=INFO
DEBUG=false
```

### frontend/.env
```
NEXT_PUBLIC_API_URL=https://yourdomain.com/api
```

### docker-compose.yml overrides
```yaml
services:
  postgres:
    restart: always
    environment:
      POSTGRES_USER: secure_user
      POSTGRES_PASSWORD: secure_password

  backend:
    restart: always
    environment:
      DATABASE_URL: postgresql://secure_user:secure_password@postgres:5432/english_agent

  frontend:
    restart: always
```

## Monitoring Alerts

Set up alerts for:
- [ ] API error rate > 1%
- [ ] Response time > 2s
- [ ] Database connection failures
- [ ] Disk space < 10%
- [ ] Memory usage > 90%
- [ ] API health check failure

## Support & Documentation

For production support:
- [ ] Create incident response runbook
- [ ] Document known issues and fixes
- [ ] Set up on-call rotation
- [ ] Create user documentation
- [ ] Set up ticketing system for bug reports

## Compliance & Security

- [ ] Enable HTTPS/SSL
- [ ] Implement WAF rules
- [ ] Set up DDoS protection
- [ ] Enable audit logging
- [ ] Regular security audits
- [ ] Implement rate limiting
- [ ] Set up user data encryption
- [ ] Document data retention policies

## Success Criteria

Deployment is successful when:
- ✅ All services running without errors
- ✅ API responding in < 500ms
- ✅ Database operations < 100ms
- ✅ User can create account and practice
- ✅ Statistics display correctly
- ✅ Error logs show no critical errors
- ✅ Backups working properly
- ✅ Monitoring alerts functional

---

**Last Updated**: February 11, 2024
**Version**: 1.0
**Maintainer**: Engineering Team
