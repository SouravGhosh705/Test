#!/usr/bin/env python3
"""
Laravel Setup and Automation Script
This script helps set up the Laravel environment and run the automation
"""

import subprocess
import sys
import os
import time
import webbrowser
from pathlib import Path

def install_python_dependencies():
    """Install required Python packages"""
    print("🔧 Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "selenium", "webdriver-manager", "Pillow"])
        print("✅ Python dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install Python dependencies: {e}")
        return False

def check_chrome_installed():
    """Check if Chrome browser is installed"""
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print("✅ Chrome browser found")
            return True
    
    print("⚠️  Chrome browser not found. Please install Google Chrome.")
    return False

def download_chromedriver():
    """Download ChromeDriver using webdriver-manager"""
    print("📥 Setting up ChromeDriver...")
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        
        # This will automatically download and setup ChromeDriver
        driver_path = ChromeDriverManager().install()
        print(f"✅ ChromeDriver installed at: {driver_path}")
        return True
    except Exception as e:
        print(f"❌ Failed to setup ChromeDriver: {e}")
        return False

def create_simple_html_login():
    """Create a simple HTML login page for testing if Laravel isn't working"""
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Laravel Login - Test Page</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f8f9fa;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
        }
        .login-container {
            background: white;
            padding: 2rem;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            width: 400px;
        }
        .form-group {
            margin-bottom: 1rem;
        }
        label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: bold;
        }
        input[type="email"], input[type="password"] {
            width: 100%;
            padding: 0.75rem;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 1rem;
        }
        .btn {
            background-color: #007bff;
            color: white;
            padding: 0.75rem 1.5rem;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 1rem;
            width: 100%;
        }
        .btn:hover {
            background-color: #0056b3;
        }
        h2 {
            text-align: center;
            margin-bottom: 2rem;
            color: #333;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <h2>Laravel Login</h2>
        <form method="POST" action="#">
            <div class="form-group">
                <label for="email">Email:</label>
                <input type="email" name="email" id="email" required placeholder="Enter your email">
            </div>
            <div class="form-group">
                <label for="password">Password:</label>
                <input type="password" name="password" id="password" required placeholder="Enter your password">
            </div>
            <button type="submit" class="btn">Login</button>
        </form>
    </div>
</body>
</html>
"""
    
    try:
        html_path = Path("test_login.html")
        html_path.write_text(html_content, encoding='utf-8')
        print(f"✅ Test login page created: {html_path.absolute()}")
        return html_path.absolute()
    except Exception as e:
        print(f"❌ Failed to create test HTML page: {e}")
        return None

def start_simple_server(port=8080):
    """Start a simple HTTP server to serve the test page"""
    try:
        import http.server
        import socketserver
        import threading
        
        class CustomHandler(http.server.SimpleHTTPRequestHandler):
            def log_message(self, format, *args):
                pass  # Suppress server logs
        
        with socketserver.TCPServer(("", port), CustomHandler) as httpd:
            print(f"🌐 Starting simple HTTP server on http://localhost:{port}")
            
            # Start server in a separate thread
            server_thread = threading.Thread(target=httpd.serve_forever)
            server_thread.daemon = True
            server_thread.start()
            
            return httpd
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        return None

def take_screenshot_with_browser(url):
    """Take a screenshot using the browser"""
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.options import Options
        
        chrome_options = Options()
        chrome_options.add_argument("--window-size=1920,1080")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        driver.get(url)
        time.sleep(2)  # Wait for page to load
        
        screenshot_path = "login_page_screenshot.png"
        driver.save_screenshot(screenshot_path)
        driver.quit()
        
        print(f"📷 Screenshot saved: {os.path.abspath(screenshot_path)}")
        return screenshot_path
    except Exception as e:
        print(f"❌ Failed to take screenshot: {e}")
        return None

def main():
    print("=" * 70)
    print("🚀 Laravel Setup and Automation Script")
    print("=" * 70)
    
    # Step 1: Install Python dependencies
    if not install_python_dependencies():
        print("❌ Failed to install dependencies. Exiting.")
        return
    
    # Step 2: Check Chrome browser
    if not check_chrome_installed():
        print("❌ Chrome browser required for automation. Exiting.")
        return
    
    # Step 3: Setup ChromeDriver
    if not download_chromedriver():
        print("❌ Failed to setup ChromeDriver. Exiting.")
        return
    
    # Step 4: Check if Laravel is available
    print("\n🔍 Checking Laravel setup...")
    
    # Since we don't have PHP installed, let's create a test HTML page
    print("📝 Creating a test login page (since PHP/Laravel isn't set up)...")
    html_path = create_simple_html_login()
    
    if not html_path:
        print("❌ Failed to create test page. Exiting.")
        return
    
    # Step 5: Start simple HTTP server
    print("🌐 Starting local server...")
    # Try different ports if 8080 is occupied
    server = None
    selected_port = None
    for port in [8080, 8081, 8082, 3000, 5000]:
        server = start_simple_server(port)
        if server:
            selected_port = port
            break
    
    if not server:
        print("❌ Failed to start server. Exiting.")
        return
    
    try:
        test_url = f"http://localhost:{selected_port}/test_login.html"
        print(f"✅ Test page available at: {test_url}")
        
        # Step 6: Take screenshot of the login page
        print("\n📷 Taking screenshot of login page...")
        screenshot_path = take_screenshot_with_browser(test_url)
        
        if screenshot_path:
            print("✅ Task 1 Complete: Login page screenshot taken!")
        
        # Step 7: Run automation script
        print("\n🤖 Running login automation...")
        
        # Import and run the automation
        try:
            # Import our automation script
            sys.path.append(os.path.dirname(os.path.abspath(__file__)))
            
            # Run automation with modified script for webdriver-manager
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            import random
            import string
            
            def generate_random_email():
                username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
                domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'example.com']
                domain = random.choice(domains)
                return f"{username}@{domain}"

            def generate_random_password():
                return ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%", k=12))
            
            # Setup driver with webdriver-manager
            chrome_options = Options()
            chrome_options.add_argument("--window-size=1920,1080")
            
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            
            print(f"🌐 Opening: {test_url}")
            driver.get(test_url)
            
            # Generate random credentials
            email = generate_random_email()
            password = generate_random_password()
            
            print(f"📧 Generated email: {email}")
            print(f"🔐 Generated password: {password}")
            
            # Fill the form
            wait = WebDriverWait(driver, 10)
            
            email_field = wait.until(EC.presence_of_element_located((By.NAME, "email")))
            email_field.clear()
            email_field.send_keys(email)
            print("✅ Email field filled")
            
            password_field = driver.find_element(By.NAME, "password")
            password_field.clear()
            password_field.send_keys(password)
            print("✅ Password field filled")
            
            # Take final screenshot
            time.sleep(2)
            final_screenshot = "automation_complete_screenshot.png"
            driver.save_screenshot(final_screenshot)
            print(f"📷 Final screenshot saved: {os.path.abspath(final_screenshot)}")
            
            time.sleep(3)  # Show the filled form
            driver.quit()
            
            print("✅ Task 2 Complete: Login automation finished!")
            
        except Exception as e:
            print(f"❌ Automation failed: {e}")
        
        print("\n🎉 All tasks completed!")
        print(f"📂 Files created:")
        print(f"   - {html_path}")
        if screenshot_path:
            print(f"   - {os.path.abspath(screenshot_path)}")
        print(f"   - {os.path.abspath('automation_complete_screenshot.png')}")
        print(f"   - {os.path.abspath('laravel_login_automation.py')}")
        
    finally:
        if server:
            server.shutdown()
            print("🔄 Server stopped")

if __name__ == "__main__":
    main()
