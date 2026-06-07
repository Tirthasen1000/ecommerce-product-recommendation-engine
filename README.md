# 🚀 E-Commerce Product Recommendation Engine

> A Data Structures & Algorithms based E-Commerce Product Recommendation System that generates personalized product suggestions using user purchase history, search activity, cart interactions, product ratings, HashMaps, Sorting, and Priority Queues.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![DSA](https://img.shields.io/badge/Data%20Structures%20%26%20Algorithms-Implemented-green?style=for-the-badge)
![OOP](https://img.shields.io/badge/OOP-Design-orange?style=for-the-badge)
![GitHub](https://img.shields.io/badge/GitHub-Portfolio%20Project-black?style=for-the-badge\&logo=github)

---

# 📌 Project Overview

Modern e-commerce platforms such as Amazon, Flipkart, Myntra, and Netflix rely heavily on recommendation systems to improve customer experience and increase sales.

This project simulates a real-world recommendation engine that:

* Analyzes user purchase history
* Tracks search behavior
* Evaluates cart activity
* Considers product ratings
* Calculates recommendation scores
* Generates personalized product suggestions

The system demonstrates how Data Structures and Algorithms are used in industry-level recommendation workflows.

---

# 🎯 Problem Statement

Online stores often contain thousands of products, making it difficult for customers to discover relevant items.

This project solves that challenge by:

* Identifying user interests
* Finding related products
* Ranking products intelligently
* Displaying personalized recommendations

---

# ✨ Key Features

✅ Product Management

✅ User Interaction Tracking

✅ Purchase History Analysis

✅ Search History Analysis

✅ Cart-Based Recommendations

✅ Similar Product Discovery

✅ Category-Wise Recommendations

✅ Similarity Score Calculation

✅ Top-N Recommendation Engine

✅ Report Generation

✅ CLI-Based Interactive Interface

---

# 🏗️ System Workflow

```text
User Activity
     │
     ▼
Purchase History
Search History
Cart Data
Ratings
     │
     ▼
Similarity Calculation
     │
     ▼
Recommendation Score
     │
     ▼
Sorting & Ranking
     │
     ▼
Priority Queue (Heap)
     │
     ▼
Top Recommended Products
```

---

# 🧠 DSA Concepts Used

| Concept               | Purpose                    |
| --------------------- | -------------------------- |
| Arrays / Lists        | Store Products & User Data |
| HashMap / Dictionary  | Fast Product & User Lookup |
| Sorting               | Product Ranking            |
| Heap / Priority Queue | Top-N Recommendations      |
| Searching             | Product Retrieval          |
| OOP                   | Product & User Modeling    |
| Similarity Scoring    | Recommendation Logic       |

---

# ⚙️ Tech Stack

### Language

* Python 3

### Concepts

* Object-Oriented Programming (OOP)
* Data Structures & Algorithms
* Recommendation Systems

### Libraries

* pandas
* heapq
* collections

---

# 📂 Project Structure

```text
E-Commerce-Product-Recommendation-Engine/
│
├── images/
│   ├── category_recommendations.png
│   ├── folder_structure.png
│   ├── products_dataset.png
│   ├── report_file.png
│   ├── report_generation.png
│   ├── similar_products.png
│   ├── top_recommendations.png
│   ├── users_dataset.png
│   └── view_products.png
│
├── data/
│   ├── products.csv
│   └── users.csv
│
├── outputs/
│   └── recommendation_report.txt
│
├── README.md
├── requirements.txt
└── main.py
```

---

# 📊 Dataset

### Product Dataset

Contains:

* Product ID
* Product Name
* Category
* Rating

### User Dataset

Contains:

* User ID
* User Name
* Purchase History
* Search History
* Cart Items

---

# 🧮 Recommendation Algorithm

The recommendation score is calculated using:

```text
Recommendation Score =
Category Match Score
+ Product Rating Score
+ Search Match Score
+ Cart Match Score
```

### Scoring Logic

| Factor         | Score       |
| -------------- | ----------- |
| Category Match | +50         |
| Search Match   | +30         |
| Cart Match     | +20         |
| Product Rating | Rating × 10 |

Products with the highest scores are recommended first.

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/E-Commerce-Product-Recommendation-Engine.git
```

## Navigate to Project Folder

```bash
cd E-Commerce-Product-Recommendation-Engine
```

## Install Dependencies

```bash
pip install pandas
```

or

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Project

```bash
python main.py
```

---

# 📌 Menu Options

```text
1. View Products
2. Top Recommendations
3. Similar Products
4. Category Recommendations
5. Generate Report
6. Exit
```

---

# 📷 Project Screenshots

## Folder Structure

![Folder Structure](./images/folder_structure.png)

## Product Dataset

![Product Dataset](./images/products_dataset.png)

## User Dataset

![User Dataset](./images/users_dataset.png)

## View Products

![View Products](./images/view_products.png)

## Top Recommendations

![Top Recommendations](./images/top_recommendations.png)

## Similar Products

![Similar Products](./images/similar_products.png)

## Category Recommendations

![Category Recommendations](./images/category_recommendations.png)

## Report Generation

![Report Generation](./images/report_generation.png)

## Generated Report

![Generated Report](./images/report_file.png)

---

# 📈 Sample Output

```text
TOP RECOMMENDATIONS

Gaming Headset
Laptop Stand
USB Hub
Python Programming
Algorithms Handbook
```

---

# 📄 Generated Report

The system automatically generates:

```text
outputs/recommendation_report.txt
```

containing the final recommendation results.

---

# ⏱️ Time Complexity Analysis

| Operation              | Complexity |
| ---------------------- | ---------- |
| Product Lookup         | O(1)       |
| User Lookup            | O(1)       |
| Recommendation Scoring | O(n)       |
| Sorting Products       | O(n log n) |
| Heap Operations        | O(log n)   |
| Top-N Recommendations  | O(n log n) |

---

# 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Data Structures & Algorithms
* HashMap-Based Data Storage
* Product Ranking Systems
* Similarity Scoring
* Heap / Priority Queue Implementation
* CSV Data Processing
* Object-Oriented Programming
* Recommendation System Design
* GitHub Project Documentation

---

# 💼 Industry Relevance

This project demonstrates concepts commonly used in:

* Amazon Product Recommendations
* Flipkart Personalized Suggestions
* Myntra Recommendation Systems
* Netflix Content Recommendations
* E-Commerce Search Optimization

---

# 🔮 Future Enhancements

* Collaborative Filtering
* Content-Based Filtering
* Machine Learning Integration
* User Authentication
* Recommendation Analytics Dashboard
* Product Search Autocomplete
* Web-Based User Interface

---

# 👨‍💻 Author

**Tirtha Sen**

Aspiring Software Developer | DSA Enthusiast | Python Developer | Machine Learning Learner

---

# ⭐ Support

If you found this project useful:

⭐ Star the Repository

🍴 Fork the Repository

📢 Share Feedback

💡 Contribute New Features

---

> **"Recommendation systems transform user behavior into personalized experiences."** 🚀
