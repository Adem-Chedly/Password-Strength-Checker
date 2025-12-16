#!/usr/bin/env python3
"""
Password Strength Checker
Analyzes password security and provides detailed feedback
"""

import re
import getpass


class PasswordChecker:
    def __init__(self):
        self.min_length = 8
        self.recommended_length = 12
        
    def check_length(self, password):
        """Check if password meets length requirements"""
        length = len(password)
        
        if length < self.min_length:
            return {
                "passed": False,
                "score": 0,
                "message": f"Too short (minimum {self.min_length} characters)"
            }
        elif length < self.recommended_length:
            return {
                "passed": True,
                "score": 1,
                "message": f"Acceptable length ({length} chars)"
            }
        else:
            return {
                "passed": True,
                "score": 2,
                "message": f"Good length ({length} chars)"
            }
    
    def check_uppercase(self, password):
        """Check for uppercase letters"""
        has_upper = bool(re.search(r'[A-Z]', password))
        
        if has_upper:
            count = len(re.findall(r'[A-Z]', password))
            return {
                "passed": True,
                "score": 1,
                "message": f"Contains {count} uppercase letter(s)"
            }
        else:
            return {
                "passed": False,
                "score": 0,
                "message": "No uppercase letters"
            }
    
    def check_lowercase(self, password):
        """Check for lowercase letters"""
        has_lower = bool(re.search(r'[a-z]', password))
        
        if has_lower:
            count = len(re.findall(r'[a-z]', password))
            return {
                "passed": True,
                "score": 1,
                "message": f"Contains {count} lowercase letter(s)"
            }
        else:
            return {
                "passed": False,
                "score": 0,
                "message": "No lowercase letters"
            }
    
    def check_digits(self, password):
        """Check for numeric digits"""
        has_digits = bool(re.search(r'\d', password))
        
        if has_digits:
            count = len(re.findall(r'\d', password))
            return {
                "passed": True,
                "score": 1,
                "message": f"Contains {count} digit(s)"
            }
        else:
            return {
                "passed": False,
                "score": 0,
                "message": "No digits"
            }
    
    def check_symbols(self, password):
        """Check for special characters"""
        has_symbols = bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password))
        
        if has_symbols:
            count = len(re.findall(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password))
            return {
                "passed": True,
                "score": 2,  # Special chars are worth more
                "message": f"Contains {count} special character(s)"
            }
        else:
            return {
                "passed": False,
                "score": 0,
                "message": "No special characters"
            }
    
    def check_common_patterns(self, password):
        """Check for common weak patterns"""
        weak_patterns = [
            (r'(.)\1{2,}', "Repeated characters (e.g., 'aaa')"),
            (r'(012|123|234|345|456|567|678|789)', "Sequential numbers"),
            (r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', 
             "Sequential letters"),
            (r'^(password|admin|user|guest|qwerty|letmein)', "Common weak password")
        ]
        
        warnings = []
        for pattern, message in weak_patterns:
            if re.search(pattern, password.lower()):
                warnings.append(message)
        
        return warnings
    
    def calculate_strength(self, total_score):
        """Determine password strength based on score"""
        # Maximum possible score: 2 (length) + 1 (upper) + 1 (lower) + 1 (digit) + 2 (symbols) = 7
        
        if total_score <= 2:
            return "🔴 WEAK", "red"
        elif total_score <= 4:
            return "🟡 MEDIUM", "yellow"
        elif total_score <= 6:
            return "🟢 STRONG", "green"
        else:
            return "🟢 VERY STRONG", "green"
    
    def analyze(self, password):
        """Perform full password analysis"""
        if not password:
            return None
        
        print("\n" + "=" * 60)
        print("🔐 PASSWORD STRENGTH ANALYSIS")
        print("=" * 60)
        
        # Run all checks
        checks = {
            "Length": self.check_length(password),
            "Uppercase": self.check_uppercase(password),
            "Lowercase": self.check_lowercase(password),
            "Digits": self.check_digits(password),
            "Symbols": self.check_symbols(password)
        }
        
        # Display results
        total_score = 0
        print("\n📊 Criteria Results:\n")
        
        for name, result in checks.items():
            status = "✓" if result["passed"] else "✗"
            print(f"  [{status}] {name:12} - {result['message']}")
            total_score += result["score"]
        
        # Check for weak patterns
        warnings = self.check_common_patterns(password)
        if warnings:
            print("\n⚠️  Security Warnings:\n")
            for warning in warnings:
                print(f"  • {warning}")
        
        # Calculate and display strength
        strength, color = self.calculate_strength(total_score)
        
        print(f"\n{'=' * 60}")
        print(f"Overall Strength: {strength}")
        print(f"Score: {total_score}/7")
        print("=" * 60)
        
        # Provide recommendations
        self.provide_recommendations(checks, warnings)
        print()
        
        return {
            "score": total_score,
            "strength": strength,
            "checks": checks,
            "warnings": warnings
        }
    
    def provide_recommendations(self, checks, warnings):
        """Provide specific recommendations for improvement"""
        recommendations = []
        
        if not checks["Length"]["passed"] or checks["Length"]["score"] < 2:
            recommendations.append(f"Use at least {self.recommended_length} characters")
        
        if not checks["Uppercase"]["passed"]:
            recommendations.append("Add uppercase letters (A-Z)")
        
        if not checks["Lowercase"]["passed"]:
            recommendations.append("Add lowercase letters (a-z)")
        
        if not checks["Digits"]["passed"]:
            recommendations.append("Add numbers (0-9)")
        
        if not checks["Symbols"]["passed"]:
            recommendations.append("Add special characters (!@#$%^&*)")
        
        if warnings:
            recommendations.append("Avoid common patterns and predictable sequences")
        
        if recommendations:
            print("\n💡 Recommendations:\n")
            for i, rec in enumerate(recommendations, 1):
                print(f"  {i}. {rec}")


def show_tips():
    """Display password security tips"""
    print("\n" + "=" * 60)
    print("🛡️  PASSWORD SECURITY TIPS")
    print("=" * 60)
    print("""
  ✓ Use at least 12 characters (longer is better)
  ✓ Mix uppercase and lowercase letters
  ✓ Include numbers and special characters
  ✓ Avoid personal information (names, birthdays)
  ✓ Don't use common words or patterns
  ✓ Use a unique password for each account
  ✓ Consider using a password manager
  ✓ Enable two-factor authentication when possible
""")
    print("=" * 60 + "\n")


def main():
    """Main application loop"""
    checker = PasswordChecker()
    
    print("\n🔐 Welcome to Password Strength Checker!")
    print("Test your password security and get recommendations.\n")
    
    while True:
        print("\nOptions:")
        print("  1. Check a password")
        print("  2. View security tips")
        print("  3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            # Use getpass to hide password input
            print("\nEnter password to check (input hidden for security):")
            password = getpass.getpass("Password: ")
            
            if password:
                checker.analyze(password)
            else:
                print("❌ No password entered.")
        
        elif choice == "2":
            show_tips()
        
        elif choice == "3":
            print("\n👋 Stay secure!\n")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
