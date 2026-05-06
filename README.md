# Student Result Management System (SRMS)

A comprehensive Python-based desktop application for managing student academic records, courses, and results with user authentication.

## 🚀 Features

### Core Functionality
- **Course Management**: Add, edit, delete, and search courses
- **Student Management**: Complete student record management
- **Result Management**: Academic result entry and calculation
- **Reporting**: View and analyze student results
- **Live Dashboard**: Real-time statistics and overview

### Security Features
- **User Authentication**: Login system with username/password
- **User Management**: Add, edit, delete user accounts
- **Role-based Access**: Admin, teacher, and staff roles
- **Session Management**: Secure logout functionality

### User Interface
- **Modern GUI**: Built with Tkinter and PIL
- **Responsive Design**: User-friendly interface
- **Professional Styling**: Consistent color scheme and fonts
- **Intuitive Navigation**: Easy access to all modules

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Required packages: `tkinter`, `PIL` (Pillow), `sqlite3`

### Installation Steps
1. Clone or download the project files
2. Install required packages:
   ```bash
   pip install Pillow
   ```
3. Run the database setup:
   ```bash
   python create_db.py
   ```
4. Launch the application:
   ```bash
   python login.py
   ```

## 🔐 Default Login Credentials

- **Username**: `admin`
- **Password**: `admin123`
- **Role**: `admin`

## 📁 Project Structure

```
rms/
├── login.py               # Login screen (entry point)
├── dashboard.py           # Main dashboard
├── course.py              # Course management
├── student.py             # Student management
├── result.py              # Result management
├── report.py              # Result reporting
├── user_management.py     # User management
├── create_db.py           # Database setup
├── rms.db                 # SQLite database
├── images/                # Application images
└── README.md              # This file
```

## 🗄️ Database Schema

### Tables
1. **users**: User authentication and roles
2. **course**: Course information
3. **student**: Student records
4. **result**: Academic results

### Sample Data
The system comes with a default admin user and sample data structure.

## 🎯 Usage Guide

### 1. Login
- Launch the application using `python login.py`
- Enter username and password
- Click "Login" or press Enter

### 2. Dashboard
- View live statistics (courses, students, results)
- Access all modules via navigation buttons
- Refresh statistics as needed

### 3. Course Management
- Add new courses with details
- Edit existing course information
- Delete courses (with confirmation)
- Search courses by name

### 4. Student Management
- Add new student records
- Update student information
- Delete student records
- Search students by roll number

### 5. Result Management
- Add student results
- Automatic percentage calculation
- Link results to students and courses

### 6. Reporting
- View individual student results
- Search results by roll number
- Delete result records

### 7. User Management
- Add new user accounts
- Manage user roles and passwords
- Delete user accounts (except admin)

## 🔧 Configuration

### Database
- SQLite database (`rms.db`)
- Automatic creation on first run
- No additional database setup required

### Customization
- Modify colors and fonts in individual modules
- Add new fields to database tables
- Extend functionality as needed

## 🚨 Security Notes

- Change default admin password after first login
- Regular password updates recommended
- Database file should be kept secure
- Backup database regularly

## 🐛 Troubleshooting

### Common Issues
1. **Import Errors**: Ensure all required packages are installed
2. **Database Errors**: Run `create_db.py` to recreate database
3. **Image Errors**: Check if `images/` folder exists with required files
4. **Login Issues**: Verify database has user records

### Error Messages
- Clear error messages with suggestions
- Database connection error handling
- User-friendly validation messages

## 📈 Future Enhancements

- [ ] Password encryption
- [ ] Data export (PDF/Excel)
- [ ] Advanced reporting
- [ ] Email notifications
- [ ] Backup/restore functionality
- [ ] Multi-language support

## 🤝 Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For technical support or questions:
- Check the troubleshooting section
- Review error messages carefully
- Ensure all prerequisites are met

## 🎉 Acknowledgments

Built with Python, Tkinter, and SQLite for educational management systems.

---

**Note**: This system is designed for educational institutions and should be used responsibly with proper data security measures.
