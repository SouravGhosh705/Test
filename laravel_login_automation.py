#!/usr/bin/env python3
"""
Laravel Login Page Automation Script
This script uses Selenium WebDriver to automate the login form on the Laravel application
"""

import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

def generate_random_email():
    """Generate a random email address"""
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'example.com']
    domain = random.choice(domains)
    return f"{username}@{domain}"

def generate_random_password():
    """Generate a random password"""
    return ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%", k=12))

def setup_chrome_driver():
    """Setup Chrome WebDriver with options"""
    chrome_options = Options()
    # Uncomment the next line to run in headless mode (without GUI)
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # You might need to specify the path to your ChromeDriver
    # service = Service('path/to/chromedriver')
    # return webdriver.Chrome(service=service, options=chrome_options)
    
    # This assumes ChromeDriver is in your PATH
    return webdriver.Chrome(options=chrome_options)

def automate_laravel_login(url="http://localhost:8000/login"):
    """
    Automate the Laravel login page
    
    Args:
        url (str): URL of the Laravel login page
    """
    driver = None
    
    try:
        print("🚀 Starting Laravel Login Automation...")
        
        # Setup WebDriver
        driver = setup_chrome_driver()
        print("✅ Chrome WebDriver initialized")
        
        # Navigate to the login page
        print(f"🌐 Navigating to: {url}")
        driver.get(url)
        
        # Wait for page to load
        wait = WebDriverWait(driver, 10)
        
        # Generate random credentials
        email = generate_random_email()
        password = generate_random_password()
        
        print(f"📧 Generated email: {email}")
        print(f"🔐 Generated password: {password}")
        
        # Common selectors for Laravel login forms
        email_selectors = [
            'input[name="email"]',
            'input[type="email"]',
            '#email',
            '.email-input',
            'input[placeholder*="email" i]'
        ]
        
        password_selectors = [
            'input[name="password"]',
            'input[type="password"]',
            '#password',
            '.password-input',
            'input[placeholder*="password" i]'
        ]
        
        # Try to find and fill email field
        email_field = None
        for selector in email_selectors:
            try:
                email_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                print(f"✅ Found email field with selector: {selector}")
                break
            except:
                continue
                
        if not email_field:
            print("❌ Could not find email field")
            return False
            
        # Clear and fill email field
        email_field.clear()
        email_field.send_keys(email)
        print("✅ Email field filled")
        
        # Try to find and fill password field
        password_field = None
        for selector in password_selectors:
            try:
                password_field = driver.find_element(By.CSS_SELECTOR, selector)
                print(f"✅ Found password field with selector: {selector}")
                break
            except:
                continue
                
        if not password_field:
            print("❌ Could not find password field")
            return False
            
        # Clear and fill password field
        password_field.clear()
        password_field.send_keys(password)
        print("✅ Password field filled")
        
        # Wait a moment to see the filled form
        print("⏳ Waiting 3 seconds to display filled form...")
        time.sleep(3)
        
        # Optional: Take a screenshot
        try:
            screenshot_path = "D:\\download\\main-laravel\\main-laravel\\login_automation_screenshot.png"
            driver.save_screenshot(screenshot_path)
            print(f"📷 Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"⚠️  Could not save screenshot: {e}")
        
        print("✅ Login form automation completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error during automation: {e}")
        return False
        
    finally:
        # Wait a moment before closing
        if driver:
            print("⏳ Waiting 2 seconds before closing...")
            time.sleep(2)
            driver.quit()
            print("🔄 Browser closed")

if __name__ == "__main__":
    print("=" * 60)
    print("🎯 Laravel Login Page Automation Script")
    print("=" * 60)
    
    # You can modify the URL here to match your Laravel application
    login_url = input("Enter the Laravel login URL (press Enter for http://localhost:8000/login): ").strip()
    
    if not login_url:
        login_url = "http://localhost:8000/login"
    
    success = automate_laravel_login(login_url)
    
    if success:
        print("\n🎉 Automation completed successfully!")
    else:
        print("\n💥 Automation failed. Please check the error messages above.")
    
    print("=" * 60)
