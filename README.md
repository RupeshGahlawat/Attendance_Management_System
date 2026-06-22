#  Employee Attendance Management System

This is a simple Python command-line project that tracks employee attendance based on their entry and exit times. It was built as a beginner project to practice Python basics like functions, loops, and conditional logic.

---

##  What this project does

The program takes entry and exit times for each employee and automatically decides their attendance status.

It classifies employees into:

- Full Day  
- Half Day  
- Short Day  
- Overtime  
- Absent  
- Invalid input  

After processing all employees, it also displays a final summary report.

---

##  How it works

The logic is based on simple working hour rules:

- Full Day → Entry early and Exit late (8 to 18 or more)  
- Overtime → Works beyond normal working hours  
- Half Day → Works only half of the day  
- Short Day → Works partial hours  
- Absent → Not enough working time  
- Invalid → Wrong input values  

---

##  How to run

Make sure Python is installed, then run:

```bash
python attendance.py