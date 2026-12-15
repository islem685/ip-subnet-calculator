# IP Subnet Calculator

A web-based IPv4 Subnet Calculator built with Python, Flask, HTML, CSS, and JavaScript.

## Overview

The IP Subnet Calculator is a web application that helps users calculate important IPv4 network information by entering an IP address with its CIDR prefix.

It provides essential subnet details in a simple and user-friendly interface.

## Features

- IPv4 address validation
- Network address calculation
- Subnet mask calculation
- Broadcast address calculation
- First usable IP address
- Last usable IP address
- Total number of addresses
- Number of usable host addresses
- Special handling for `/31` and `/32` prefixes

## Technologies Used

- **Python** – Network calculation logic
- **Flask** – Backend and API
- **HTML5** – Web page structure
- **CSS3** – User interface styling
- **JavaScript** – Frontend interaction and API requests
- **Git & GitHub** – Version control

## Project Structure

```text
ip-subnet-calculator/
│
├── main.py
├── subnet.py
├── test_main.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/islem685/ip-subnet-calculator.git
```

### 2. Navigate to the project folder

```bash
cd ip-subnet-calculator
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Example

Input:

```text
192.168.1.10/24
```

Expected network information:

| Parameter | Result |
|---|---|
| Network Address | 192.168.1.0 |
| Subnet Mask | 255.255.255.0 |
| Broadcast Address | 192.168.1.255 |
| First Usable IP | 192.168.1.1 |
| Last Usable IP | 192.168.1.254 |
| Total Addresses | 256 |
| Usable Addresses | 254 |

## Running Tests

Run the unit tests using:

```bash
python -m unittest
```

## Learning Objectives

This project was developed to practice:

- IPv4 addressing and subnetting
- CIDR notation
- Network and broadcast address calculations
- Python programming
- Flask backend development
- Frontend and backend integration
- REST API communication
- Git and GitHub version control

## Author

**Islem Jlejla**
 Student – Networks and IT Services (RSI)

GitHub: [@islem685](https://github.com/islem685)
