# 🚕 Taxi OBC (On-Board Computer) System

A modern Django web application simulating an On-Board Computer (OBC) system for taxi management with real-time tracking, course management, media control, and interactive maps.

![Django](https://img.shields.io/badge/Django-4.2.7-green)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.6.0-blue)
![Python](https://img.shields.io/badge/Python-3.8+-yellow)
![License](https://img.shields.io/badge/License-MIT-blue)

## ✨ Features

### 🗺️ **Interactive Maps & Location Tracking**
- Real-time map integration with Leaflet.js
- Course location markers and route visualization
- Default location set to Tangier, Morocco
- Interactive course creation with map selection

### 🚀 **Real-Time Course Management**
- Live course tracking with instant start/stop functionality
- Real-time price updates every 5 seconds
- Maximum 3 simultaneous active courses
- Course completion tracking and history
- Delete functionality for completed courses

### 🎵 **Media Control System**
- Bluetooth simulation for music playback
- Music library management
- Dark purple-themed media interface
- Audio file upload and management

### 📊 **Dashboard & Analytics**
- Modern dashboard with course statistics
- Driver management system
- Course performance metrics
- Real-time timer display in navigation

### 🎨 **Modern UI/UX**
- Responsive design with Tailwind CSS
- Dark theme with gradient accents
- Smooth animations and transitions
- Mobile-friendly interface

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Frontend**: Tailwind CSS 3.6.0
- **Maps**: Leaflet.js
- **Database**: SQLite (development)
- **Real-time Updates**: AJAX/JavaScript
- **Styling**: Custom CSS with gradients and animations

## 📋 Prerequisites

Before running this project, make sure you have:

- Python 3.8 or higher
- pip (Python package installer)
- Git

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/taxi-obc-project.git
cd taxi-obc-project
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 📁 Project Structure

```
obc_taxi_project/
├── core/                    # Core taxi management functionality
├── course_manager/          # Course tracking and management
├── dashboard/              # Dashboard and analytics
├── media_control/          # Media and Bluetooth simulation
├── theme/                  # Tailwind CSS theme configuration
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS, images)
├── media/                  # User-uploaded files
└── manage.py              # Django management script
```

## 🎯 Key Features Explained

### Course Management
- **Create Courses**: Add new taxi courses with location, destination, and pricing
- **Real-time Tracking**: Monitor active courses with live price updates
- **Course Control**: Start, stop, and complete courses instantly
- **History Management**: View and delete completed courses

### Map Integration
- **Interactive Maps**: Leaflet.js integration for course visualization
- **Location Markers**: Display course start and end points
- **Route Planning**: Visual course planning with map selection

### Media System
- **Bluetooth Simulation**: Simulated Bluetooth connectivity
- **Music Library**: Upload and manage audio files
- **Playback Control**: Play, pause, and control music playback

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the root directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
```

### Tailwind CSS Configuration
The project uses Tailwind CSS with custom configuration in `theme/static_src/input.css`.

## 🚀 Deployment

### Production Setup
1. Set `DEBUG=False` in settings
2. Configure your production database
3. Set up static file serving
4. Configure your web server (nginx, Apache)

### Docker Deployment (Optional)
```bash
docker build -t taxi-obc .
docker run -p 8000:8000 taxi-obc
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Django community for the excellent framework
- Tailwind CSS for the utility-first CSS framework
- Leaflet.js for the interactive maps
- All contributors and testers

## 📞 Support

If you have any questions or need support:

- Create an issue on GitHub
- Contact: your.email@example.com
- Documentation: [Wiki](https://github.com/yourusername/taxi-obc-project/wiki)

---

⭐ **Star this repository if you found it helpful!** 