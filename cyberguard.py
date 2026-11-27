# ==========================================================
# PROJECT 01: CYBERGUARD
# Personal Account Security Monitoring System
# Author : Nicholas Anankpieng
# Date   : 27 November 2026
# ==========================================================

analyst_name = "Nicholas Anankpieng"

# ---------- FEATURE 1: WELCOME SCREEN ----------
print("========================================")
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst " + analyst_name + "!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

# ---------- FEATURE 2: USER INFORMATION COLLECTION ----------
username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password: ")
age = int(input("Enter age: "))
ip_address = input("Enter IP address: ")
failed_attempts = int(input("Enter number of failed login attempts: "))
status_input = input("Is the account Active or Inactive? ")

# Convert the account status answer into a Boolean
if status_input.strip().lower() == "active":
    account_active = True
else:
    account_active = False

# Convert the status Boolean into text for the report
if account_active:
    status_text = "ACTIVE"
else:
    status_text = "INACTIVE"

# A float value: how close the account is to the 5-attempt critical limit
risk_percentage = failed_attempts / 5 * 100

# ---------- FEATURE 4: PASSWORD STRENGTH CHECKER ----------
password_length = len(password)

if password_length < 8:
    password_strength = "WEAK"
elif password_length < 12:
    password_strength = "MODERATE"
else:
    password_strength = "STRONG"

# ---------- FEATURE 3: SECURITY THREAT DETECTION ----------
# Decide the threat level, recommendation and the main login message
if failed_attempts >= 5:
    threat_level = "HIGH"
    recommendation = "Investigate the login activity and secure\nthe account immediately."
elif not account_active:
    threat_level = "ACCOUNT INACTIVE"
    recommendation = "Keep the account disabled until its owner\nis verified. Review recent activity."
elif failed_attempts >= 1:
    threat_level = "MEDIUM"
    recommendation = "Monitor the account and remind the user\nto use a strong, unique password."
else:
    threat_level = "LOW"
    recommendation = "No action required. Continue routine\nmonitoring."

# Extra recommendation if the password is weak
if password_strength == "WEAK":
    recommendation = recommendation + "\nAlso: ask the user to choose a stronger password."

# ---------- FEATURE 5: SECURITY ANALYST REPORT ----------
print()
print("========================================")
print("          CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + status_text)
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_strength)
print("Failed Login Attempts: " + str(failed_attempts))
print("Brute-Force Risk Score: " + str(risk_percentage) + "%")
print()
print("THREAT DETECTION")
print("----------------------------------------")

# Login attempt checks
if failed_attempts == 0:
    print("[OK] No failed login attempts detected.")
elif failed_attempts >= 1 and failed_attempts <= 4:
    print("[LOW] Low security alert: " + str(failed_attempts) + " failed login attempt(s) recorded.")
else:
    print("[CRITICAL] Multiple failed login attempts!")
    print("[WARNING] Possible brute-force attack detected.")

# Account status checks
if not account_active:
    print("[NOTICE] Account is inactive. Access is currently disabled.")
elif failed_attempts < 5:
    print("[OK] No critical login threat detected.")

print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")
print(recommendation)
print()
print("Report prepared by: " + analyst_name)
print("Analyst Role: Junior Cybersecurity Analyst")
print()
print("========================================")
print("          END OF SECURITY REPORT")
print("========================================")

# ---------- TYPE CHECK (demonstrates type()) ----------
print()
print("DATA TYPES USED (for learning purposes)")
print("----------------------------------------")
print("username:        " + str(type(username)))
print("age:             " + str(type(age)))
print("failed_attempts: " + str(type(failed_attempts)))
print("account_active:  " + str(type(account_active)))
print("risk_percentage: " + str(type(risk_percentage)))