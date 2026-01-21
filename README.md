# Bilibili Automation Test Framework

## 📖 Introduction
This is a **Behavior-Driven Development (BDD)** automation testing framework designed for [Bilibili](https://www.bilibili.com). Built with **Python**, **Selenium**, and **Behave**, it demonstrates a professional approach to web automation using the **Page Object Model (POM)** design pattern.

The framework simulates a real user journey: visiting the homepage, searching for a specific keyword ("Selenium Python"), navigating to the search results, clicking the first video, and verifying the playback page.

## 🚀 Key Features
* **Page Object Model (POM):** Separates test logic (Steps) from UI details (Pages) for better maintainability.
* **BDD / Gherkin Syntax:** Uses natural language (`Given`, `When`, `Then`) to describe test scenarios.
* **Robust Element Location:** Utilizes stable **XPath** strategies to handle dynamic web elements.
* **Smart Waiting:** Implements `WebDriverWait` and `EC` (Expected Conditions) to handle asynchronous page loads.
* **Performance Optimization:** Uses Chrome's `eager` page loading strategy to speed up execution.
* **Evidence Collection:** Automatically captures and saves screenshots upon successful validation.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Web Automation:** Selenium WebDriver
* **Test Framework:** Behave
* **Browser:** Google Chrome

## 📂 Project Structure

    Bilibili_Auto_Test/
    ├── features/
    │   ├── steps/
    │   │   └── bili_steps.py    # Step definitions (Logic layer)
    │   └── search.feature       # Gherkin feature file (Scenario layer)
    ├── pages/
    │   ├── base_page.py         # Base class with common WebDriver methods
    │   └── home_page.py         # Page object for Bilibili Home & Search
    ├── screenshots/             # Directory for test execution screenshots
    ├── requirements.txt         # Python dependencies
    └── README.md                # Project documentation

## ⚙️ Installation & Setup

### 1. Prerequisites
* Python 3.7 or higher installed.
* Google Chrome browser installed.

### 2. Clone the Repository

    git clone [https://github.com/YOUR_USERNAME/Bilibili_Auto_Test.git](https://github.com/YOUR_USERNAME/Bilibili_Auto_Test.git)
    cd Bilibili_Auto_Test

### 3. Install Dependencies

    pip install -r requirements.txt

## ▶️ How to Run
To execute the automation test, simply run the following command in your terminal:

    behave

### Expected Output
1. Chrome browser launches automatically.
2. Navigates to Bilibili and searches for "Selenium Python".
3. Clicks the first video result.
4. Verifies that the video page is loaded.
5. **A screenshot is saved** in the `screenshots/` folder.
6. The browser closes automatically.

---
*Created by [Singkit Hoi]*
