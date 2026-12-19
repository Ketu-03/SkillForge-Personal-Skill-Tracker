# 🚀 SkillForge – Personal Skill Growth Tracker

### Track Your Skills. Build Your Future.

SkillForge is a web-based Personal Skill Growth Tracker developed to help students manage their technical skills, organize learning activities, and monitor their personal development.

## 🎯 Project Overview

SkillForge provides a centralized platform where users can add skills, set learning goals, manage daily activities, and track their progress through an interactive dashboard.

## ✨ Features

- User Registration and Login
- Secure Password Hashing
- Add and Manage Skills
- Set Current and Target Skill Levels
- Create Learning Activities
- Edit and Delete Activities
- Mark Activities as Completed
- Automatic Progress Percentage Calculation
- Daily Learning Streak Tracking
- Personalized Dashboard

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Page structure |
| CSS | User interface design |
| Jinja2 | Dynamic page rendering |
| SQLite | Database management |
| Werkzeug | Password hashing |

## 📂 Project Structure

```text
SkillForge/
│
├── app.py
├── database.py
├── database/
│   └── skillforge.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── add_skill.html
│   └── add_activity.html
│
├── static/
│   └── css/
│       └── style.css
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Execution

1. Clone the repository.

2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 📊 Progress Tracking

SkillForge calculates activity completion percentage using:

Progress = (Completed Activities / Total Activities) × 100

It also tracks consecutive learning days through its streak feature.

## 🎓 Project Information

**Project Name:** SkillForge – Personal Skill Growth Tracker

**Domain:** Web Application Development

**Developed Using:** Python Flask and SQLite

**Project Type:** B.Tech CSE PBL Project

## 🔮 Future Enhancements

- Advanced progress analytics
- Email notifications
- Achievement badges
- AI-based learning recommendations
- Mobile application support

## 🏁 Conclusion

SkillForge encourages students to develop consistent learning habits by providing an organized platform to manage skills, track activities, and monitor personal growth.
