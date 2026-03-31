🐍 Python Logic Lab 5 – Loops Practice

A hands-on Python lab for mastering loops, algorithms, and basic data structures. Solve common algorithmic problems while strengthening your problem-solving and coding skills.

🚀 Overview

This project contains several algorithmic challenges implemented using Python loops and fundamental data structures. Each function demonstrates practical loop patterns and problem-solving techniques, perfect for honing your Python skills.

📚 Functions Implemented
1. market_revenue(transactions)

Calculate the total revenue from a list of transactions.

Input: List[Tuple[item_name, quantity, price]]
Output: Total revenue as int
[("apple", 4, 5), ("banana", 10, 2)]  # → 40
2. longest_unique_word(sentence)

Find the longest word that appears only once in a sentence.

Input: str sentence
Output: Longest unique word or empty string
"data science is fun and science is powerful"  # → "powerful"
3. two_sum(nums, target)

Find indices of two numbers that sum to a given target.

Input: List of integers, target integer
Output: List of two indices [i, j]
[2, 7, 11, 15], 9  # → [0, 1]
4. peak_temperatures(temps)

Identify peak temperatures (higher than both neighbors).

Input: List of temperature values
Output: List of peak temperatures
[30, 32, 31, 35, 33]  # → [32, 35]
5. email_filter(emails)

Validate email addresses using regex.

Input: List of email strings
Output: Dictionary with "valid" and "invalid" lists
["user@example.com", "bad-email"]  # → {"valid": ["user@example.com"], "invalid": ["bad-email"]}
6. stock_profit(prices)

Calculate maximum profit from stock price fluctuations.

Input: List of stock prices
Output: Maximum possible profit (buy low, sell high)
[7, 1, 5, 3, 6, 4]  # → 5
7. inventory_projection(stock, daily_sales)

Project when inventory will run out based on daily sales.

Input: Initial stock and list of daily sales
Output: Message indicating when stock runs out or remaining stock
stock = 20
daily_sales = [3, 4, 5, 6]  # → "Inventory runs out on day 4"
⚡ Example Usage
import loops as lp

# Total revenue
revenue = lp.market_revenue([("apple", 4, 5), ("banana", 10, 2)])
print(f"Total revenue: ${revenue}")

# Longest unique word
word = lp.longest_unique_word("data science is fun and science is powerful")
print(f"Longest unique word: {word}")

# Two-sum indices
indices = lp.two_sum([2, 7, 11, 15], 9)
print(f"Indices that sum to target: {indices}")
🧪 Running Tests

This project includes comprehensive tests in test_loops.py. Tests cover:

Basic functionality
Edge cases (empty input, no solutions)
Randomized scenarios for robustness
Using pytest (recommended)
python -m pytest test_loops.py
Using Python’s unittest
python -m unittest test_loops.py
✅ Learning Objectives
Master loop control structures (for, while)
Work with dictionaries for counting/frequency
Use list comprehensions and filtering
Implement basic algorithms step-by-step
Validate data using regular expressions
Handle edge cases gracefully
Practice test-driven development

Author/Developer
Letsoenyo Clen Bongane