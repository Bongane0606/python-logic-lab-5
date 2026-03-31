import re
def market_revenue(transactions):
    total_revenue = 0
    for quantity, price in transactions:
        total_revenue += quantity * price
    return total_revenue

def longest_unique_word(sentence):

    if not sentence:
        return ""
    
    words = sentence.split()
    
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    
    unique_words = [word for word in words if counts[word] == 1]
    
    if not unique_words:
        return ""
    
    longest_word = unique_words[0]
    for word in unique_words:
        if len(word) > len(longest_word):
            longest_word = word
            
    return longest_word

def two_sum(nums, target):

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

def peak_temperatures(temps):
    peak = []
    for i in range(1, len(temps) - 1):
        if temps[i] > temps[i-1] and temps[i] > temps[i+1]:
            peak.append(temps[i])
    return peak

def email_filter(emails):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    valid = []
    invalid = []
        
    for email in emails:
        if re.match(pattern, email):
            valid.append(email)
        else:
            invalid.append(email)
    
    return {
        "valid": valid,
        "invalid": invalid
    }
def stock_profit(prices):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        if price < min_price:
            min_price = price
        profit = price - min_price
        if profit > max_profit:
            max_profit = profit
    
    return max_profit

def inventory_projection(stock, daily_sales):

    for day, sales in enumerate(daily_sales, start=1):
        stock -= sales
        if stock <= 0:
            return f"Inventory will run out on day {day}."
    
    return f"Inventory lasts entire period. Remaining stock: {stock}"