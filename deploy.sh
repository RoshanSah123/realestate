#!/bin/bash

echo "🚀 Deploying EstatePro Sydney..."

# Check git status
if [ ! -d .git ]; then
    echo "📦 Initializing git repository..."
    git init
    git add .
    git commit -m "Initial commit"
fi

# Create production requirements
echo "📝 Creating requirements.txt..."
cat > requirements.txt << 'EOL'
Flask==2.3.3
gunicorn==21.2.0
python-dotenv==1.0.0
EOL

# Create Procfile
echo "📝 Creating Procfile..."
echo "web: gunicorn app:app" > Procfile

# Create runtime.txt
echo "📝 Creating runtime.txt..."
echo "python-3.11.0" > runtime.txt

echo "✅ Ready for deployment!"
echo ""
echo "To deploy on Render:"
echo "1. Push to GitHub:"
echo "   git add ."
echo "   git commit -m 'Ready for deploy'"
echo "   git push origin main"
echo ""
echo "2. Go to render.com and connect your repository"
echo ""
echo "To deploy on PythonAnywhere:"
echo "1. Upload files to PythonAnywhere"
echo "2. Set up virtual environment"
echo "3. Configure WSGI file"
echo ""
echo "📱 Your app will be live soon!"
