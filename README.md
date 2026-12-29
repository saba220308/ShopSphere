# ShopSphere – E-Commerce Web Application

## Project Overview

ShopSphere is a full-stack E-Commerce Web Application developed to provide a simple and user-friendly online shopping experience. The application allows users to explore products, view product details, and access their accounts through a secure authentication system.

The project uses Python Flask for backend development and SQLite for database management, with a premium black-and-gold user interface.

## Objectives

- Develop a responsive online shopping platform.
- Implement user registration and login functionality.
- Provide role-based access for Admin and User.
- Manage product information using a database.
- Build a foundation for shopping cart and order management.

## Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database management |
| Werkzeug | Password hashing |
| Flask-WTF | CSRF protection |

## Key Features

### 1. Product Catalog
- Display available products.
- View individual product details.
- Search and filter products.
- Sort products by price.

### 2. User Authentication
- User registration.
- Secure login and logout.
- Password hashing.
- Session management.

### 3. Role-Based Access
- Admin account creation.
- Separate Admin and User dashboards.
- Protected admin routes.
- Customer account information.

### 4. Database Management
- SQLite database integration.
- User management.
- Product and category management.
- Cart and order database tables.

## Project Structure

```text
ShopSphere/
│
├── app.py
├── database.py
├── init_db.py
├── create_admin.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   ├── products.html
│   ├── product_detail.html
│   ├── login.html
│   ├── register.html
│   ├── user_dashboard.html
│   └── admin_dashboard.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        ├── script.js
        └── products.js
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ShopSphere.git
cd ShopSphere
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
SHOPSPHERE_SECRET_KEY=your_secure_secret_key
```

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Step 5: Initialize the Database

```bash
python init_db.py
```

### Step 6: Create an Admin Account

```bash
python create_admin.py
```

Follow the terminal prompts to create your admin account.

### Step 7: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Database

ShopSphere uses SQLite as its database. The database contains tables for:

- Users
- Categories
- Products
- Cart Items
- Orders
- Order Items

The database is initialized automatically through the `init_db.py` script.

## Project Development Status

- [x] Flask backend setup
- [x] Premium black-and-gold interface
- [x] Product catalog
- [x] Product details
- [x] SQLite database integration
- [x] User registration and authentication implementation
- [x] Role-based dashboard implementation
- [ ] Shopping cart functionality
- [ ] Checkout functionality
- [ ] Order tracking interface
- [ ] Admin product management interface

## Future Enhancements

- Add-to-cart and cart management.
- Checkout and order placement.
- Order history and tracking.
- Admin product management.
- Improved responsive design.
- Order status management.

## Author

**Sabarish S**

B.Tech – Artificial Intelligence and Data Science

## License

This project is developed for educational and learning purposes.
