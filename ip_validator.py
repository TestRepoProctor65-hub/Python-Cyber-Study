# Author: Michael Proctor
# Date: 2026-01-11
# Description: Day 1-2 IP Validator Exercise (Study Plan Source 12-13)

def validate_ip(ip_input):
    # 1. Split the string by "."
    parts = ip_input.split(".")
    
    # 2. Check if there are exactly 4 parts
    if len(parts) != 4:
        return False
    
    # 3. Loop through each part
    for part in parts:
        # Check if the part is a digit (0-9)
        if not part.isdigit():
            return False
        
        # Convert to integer to check range (0-255)
        number = int(part)
        if number < 0 or number > 255:
            return False
            
    # If all checks pass
    return True 

# --- Main Execution ---
print("--- IP Address Validator ---")
user_ip = input("Enter an IP address to validate: ")

if validate_ip(user_ip):
    print(f"[SUCCESS] {user_ip} is a VALID IP address.")
else:
    print(f"[ERROR] {user_ip} is INVALID.")