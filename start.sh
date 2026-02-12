#!/bin/bash

# English Learning Agent - Quick Start Script

echo "🎯 Starting English Learning Agent..."
echo "====================================="

# Check for OpenAI API key
if [ -z "$OPENAI_API_KEY" ]; then
    if [ ! -f "backend/.env" ]; then
        echo "❌ backend/.env not found and OPENAI_API_KEY environment variable not set"
        echo "Please create backend/.env with your OpenAI API key"
        exit 1
    fi
    
    if ! grep -q "OPENAI_API_KEY=sk-" backend/.env; then
        echo "❌ OpenAI API key not configured in backend/.env"
        echo "Please add: OPENAI_API_KEY=sk-..."
        exit 1
    fi
fi

# Start services
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to start..."
sleep 10

# Check if services are running
echo "🔍 Checking service health..."

# Check backend
if curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
    echo "✅ Backend is running"
else
    echo "❌ Backend failed to start"
    docker-compose logs backend
    exit 1
fi

# Check frontend
if curl -s http://localhost:3000 > /dev/null 2>&1; then
    echo "✅ Frontend is running"
else
    echo "⚠️  Frontend may still be starting..."
fi

echo ""
echo "🎉 Application is ready!"
echo "========================"
echo ""
echo "📱 Open your browser and go to:"
echo "   http://localhost:3000"
echo ""
echo "📚 API Documentation:"
echo "   http://localhost:8000/docs"
echo ""
echo "🛑 To stop the services:"
echo "   docker-compose down"
