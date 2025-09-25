# Main Laravel Project

<p align="center">
  <a href="https://laravel.com" target="_blank">
    <img src="https://raw.githubusercontent.com/laravel/art/master/logo-lockup/5%20SVG/2%20CMYK/1%20Full%20Color/laravel-logolockup-cmyk-red.svg" width="400" alt="Laravel Logo">
  </a>
</p>

## About This Project

This is a Laravel-based web application that includes automation testing capabilities. The project uses Laravel 10.x and includes Selenium-based automation testing for login functionality.

## Features

- Laravel 10.x framework
- Socialite integration for social media login
- Auditing capabilities with owen-it/laravel-auditing
- Selenium-based automation testing

## Requirements

### PHP Dependencies
- PHP ^8.1
- Laravel Framework ^10.10
- Laravel Sanctum ^3.3
- Laravel Socialite ^5.23
- Laravel Tinker ^2.8
- owen-it/laravel-auditing

### Python Dependencies (for automation)
- selenium >= 4.15.0
- webdriver-manager >= 4.0.0
- Pillow >= 10.0.0

## Installation

1. Clone the repository
```bash
git clone <repository-url>
```

2. Install PHP dependencies
```bash
composer install
```

3. Copy .env.example to .env and configure your environment
```bash
cp .env.example .env
```

4. Generate application key
```bash
php artisan key:generate
```

5. Run migrations
```bash
php artisan migrate
```

6. Install Python dependencies (for automation testing)
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application
```bash
php artisan serve
```

### Running Automation Tests
```bash
python run_automation.py
```

or use the setup and run script:
```bash
python setup_and_run.py
```

## Automation Testing

This project includes Selenium-based automation testing for login functionality. The automation scripts:

- Test the login process
- Take screenshots of the login process
- Verify successful login

## Project Structure

- `app/` - Contains the core code of the application
- `config/` - Contains all configuration files
- `database/` - Contains database migrations and seeders
- `db/` - Contains SQL schema file
- `public/` - Contains publicly accessible files
- `resources/` - Contains views and uncompiled assets
- `routes/` - Contains all route definitions
- `tests/` - Contains automated tests
- `*.py` files - Python automation scripts

## License

The Laravel framework is open-sourced software licensed under the [MIT license](https://opensource.org/licenses/MIT).
