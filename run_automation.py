#!/usr/bin/env python3
"""
Simple Laravel Login Automation Demo
This script demonstrates the automation tasks requested
"""

import subprocess
import sys
import os
import time
from pathlib import Path

def install_selenium():
    """Install Selenium and webdriver-manager"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "selenium", "webdriver-manager"])
        print("✅ Selenium installed successfully")
        return True
    except:
        print("❌ Failed to install Selenium")
        return False

def create_login_page():
    """Create a simple HTML login page"""
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Laravel Login</title>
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
            box-sizing: border-box;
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
</html>"""
    
    try:
        with open("laravel_login.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"✅ Login page created: {os.path.abspath('laravel_login.html')}")
        return os.path.abspath('laravel_login.html')
    except Exception as e:
        print(f"❌ Failed to create login page: {e}")
        return None

def take_screenshot_of_page(html_file):
    """Take a screenshot of the login page"""
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.options import Options
        
        print("📷 Taking screenshot of login page...")
        
        chrome_options = Options()
        chrome_options.add_argument("--window-size=1920,1080")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Open the HTML file directly
        file_url = f"file:///{html_file.replace(os.sep, '/')}"
        driver.get(file_url)
        time.sleep(2)
        
        screenshot_path = "task1_login_screenshot.png"
        driver.save_screenshot(screenshot_path)
        driver.quit()
        
        print(f"✅ Task 1 Complete - Screenshot saved: {os.path.abspath(screenshot_path)}")
        return screenshot_path
        
    except Exception as e:
        print(f"❌ Failed to take screenshot: {e}")
        return None

def automate_login_form(html_file):
    """Automate filling the login form with random values"""
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        import random
        import string
        
        print("🤖 Starting login form automation...")
        
        chrome_options = Options()
        chrome_options.add_argument("--window-size=1920,1080")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Open the HTML file
        file_url = f"file:///{html_file.replace(os.sep, '/')}"
        driver.get(file_url)
        
        # Generate random credentials
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        email = f"{username}@example.com"
        password = ''.join(random.choices(string.ascii_letters + string.digits + "!@#$", k=10))
        
        print(f"📧 Generated email: {email}")
        print(f"🔐 Generated password: {password}")
        
        # Wait for elements and fill the form
        wait = WebDriverWait(driver, 10)
        
        # Fill email field
        email_field = wait.until(EC.presence_of_element_located((By.NAME, "email")))
        email_field.clear()
        email_field.send_keys(email)
        print("✅ Email field filled")
        
        # Fill password field
        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(password)
        print("✅ Password field filled")
        
        # Take screenshot of completed form
        time.sleep(2)
        final_screenshot = "task2_automation_complete.png"
        driver.save_screenshot(final_screenshot)
        print(f"📷 Final screenshot saved: {os.path.abspath(final_screenshot)}")
        
        # Keep the browser open for 5 seconds to see the result
        print("⏳ Keeping browser open for 5 seconds to show filled form...")
        time.sleep(5)
        
        driver.quit()
        print("✅ Task 2 Complete - Login automation finished!")
        return True
        
    except Exception as e:
        print(f"❌ Automation failed: {e}")
        return False

def main():
    print("=" * 80)
    print("🎯 Laravel Login Page Automation Demo")
    print("=" * 80)
    
    # Step 1: Install dependencies
    print("🔧 Installing dependencies...")
    if not install_selenium():
        return
    
    # Step 2: Create login page
    print("\n📝 Creating login page...")
    html_file = create_login_page()
    if not html_file:
        return
    
    # Step 3: Take screenshot (Task 1)
    print("\n📷 Task 1: Taking screenshot of login page...")
    screenshot = take_screenshot_of_page(html_file)
    
    # Step 4: Automate login form (Task 2) 
    print("\n🤖 Task 2: Automating login form...")
    automation_success = automate_login_form(html_file)
    
    # Summary
    print("\n" + "=" * 80)
    print("📊 TASK SUMMARY")
    print("=" * 80)
    
    if screenshot:
        print("✅ Task 1: Login page screenshot completed")
        print(f"   📄 HTML file: {html_file}")
        print(f"   📷 Screenshot: {screenshot}")
    else:
        print("❌ Task 1: Screenshot failed")
    
    if automation_success:
        print("✅ Task 2: Login automation completed")
        print("   📧 Random email generated and filled")
        print("   🔐 Random password generated and filled")
        print("   📷 Final screenshot taken")
    else:
        print("❌ Task 2: Automation failed")
    
    print("\n🎉 Demo completed!")
    print("=" * 80)

if __name__ == "__main__":
    main()
