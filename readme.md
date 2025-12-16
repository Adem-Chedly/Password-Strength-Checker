# 🔐 Password Strength Checker

A comprehensive Python CLI tool that analyzes password security and provides actionable feedback to improve password strength.

## ✨ Features

- 🔍 **Multi-Criteria Analysis**
  - Length validation (minimum 8, recommended 12+)
  - Uppercase letter detection
  - Lowercase letter detection
  - Digit detection
  - Special character detection

- ⚠️ **Security Warnings**
  - Detects repeated characters
  - Identifies sequential patterns
  - Flags common weak passwords

- 📊 **Strength Scoring**
  - Weak (0-2 points)
  - Medium (3-4 points)
  - Strong (5-6 points)
  - Very Strong (7 points)

- 💡 **Smart Recommendations**
  - Personalized improvement suggestions
  - Security best practices
  - Actionable tips

- 🔒 **Privacy-Focused**
  - Hidden password input using `getpass`
  - No password storage or logging

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher (standard library only)

### Installation

1. Clone or download the project:
   ```bash
   cd password-checker
   ```

2. Make executable (optional, Linux/Mac):
   ```bash
   chmod +x checker.py
   ```

### Usage

Run the checker:
```bash
python checker.py
```

Or directly (if executable):
```bash
./checker.py
```

## 📚 How It Works

### Scoring System

Each criterion contributes to the overall score:

| Criterion | Points | Description |
|-----------|--------|-------------|
| Length (8-11) | 1 | Minimum acceptable |
| Length (12+) | 2 | Recommended length |
| Uppercase | 1 | Has A-Z characters |
| Lowercase | 1 | Has a-z characters |
| Digits | 1 | Has 0-9 characters |
| Symbols | 2 | Has special chars (!@#$...) |

**Maximum Score: 7 points**

### Strength Ratings

- 🔴 **WEAK (0-2)**: Easily cracked, not secure
- 🟡 **MEDIUM (3-4)**: Basic security, needs improvement
- 🟢 **STRONG (5-6)**: Good security for most uses
- 🟢 **VERY STRONG (7)**: Excellent security

## 💡 Example Output

```
============================================================
🔐 PASSWORD STRENGTH ANALYSIS
============================================================

📊 Criteria Results:

  [✓] Length       - Good length (14 chars)
  [✓] Uppercase    - Contains 2 uppercase letter(s)
  [✓] Lowercase    - Contains 8 lowercase letter(s)
  [✓] Digits       - Contains 2 digit(s)
  [✓] Symbols      - Contains 2 special character(s)

============================================================
Overall Strength: 🟢 VERY STRONG
Score: 7/7
============================================================
```

## 🔍 Security Patterns Detected

The checker identifies common weak patterns:

- **Repeated Characters**: `aaa`, `111`, `@@@`
- **Sequential Numbers**: `123`, `456`, `789`
- **Sequential Letters**: `abc`, `def`, `xyz`
- **Common Passwords**: `password`, `admin`, `qwerty`

## 🛡️ Security Best Practices

### Creating Strong Passwords

1. **Length Matters**: Use 12+ characters minimum
2. **Mix It Up**: Combine uppercase, lowercase, numbers, symbols
3. **Be Random**: Avoid predictable patterns
4. **Stay Unique**: Different password for each account
5. **Use Tools**: Consider a password manager
6. **Add Layers**: Enable two-factor authentication

### What to Avoid

- ❌ Personal information (names, birthdays)
- ❌ Dictionary words
- ❌ Common substitutions (@ for a, 3 for e)
- ❌ Keyboard patterns (qwerty, asdf)
- ❌ Repeated characters (aaa, 111)

## 🛠️ Technical Details

### Regular Expressions Used

```python
r'[A-Z]'           # Uppercase letters
r'[a-z]'           # Lowercase letters
r'\d'              # Digits
r'[!@#$%^&*...]'   # Special characters
r'(.)\1{2,}'       # Repeated characters
```

### Code Structure

```
PasswordChecker (Class)
├── check_length()         # Length validation
├── check_uppercase()      # Uppercase detection
├── check_lowercase()      # Lowercase detection
├── check_digits()         # Digit detection
├── check_symbols()        # Symbol detection
├── check_common_patterns()# Weak pattern detection
├── calculate_strength()   # Strength determination
├── analyze()             # Main analysis function
└── provide_recommendations() # Improvement suggestions
```

## 🎯 Learning Outcomes

This project teaches:

- ✅ **Regex Patterns**: Complex pattern matching
- ✅ **Conditional Logic**: Multi-criteria evaluation
- ✅ **Security Basics**: Password best practices
- ✅ **Input Validation**: Secure input handling
- ✅ **Code Organization**: Class-based design
- ✅ **User Feedback**: Clear, actionable output

## 🚀 Future Enhancements

Ideas for extending this project:

- [ ] Password generation feature
- [ ] Entropy calculation
- [ ] Dictionary word detection
- [ ] Breach database checking (Have I Been Pwned API)
- [ ] Save/export analysis results
- [ ] Batch password testing
- [ ] GUI version with Tkinter
- [ ] Password strength comparison
- [ ] Multilingual support

## 📊 Testing Examples

Try these passwords to see different strength levels:

```
Weak:      abc123
Medium:    MyPassword123
Strong:    MyP@ssw0rd2024!
Very Strong: Tr0pic@l-P@ssw0rd$2024!
```

## 🔒 Privacy Note

This tool runs entirely locally on your machine. Your passwords are:
- Never stored or logged
- Never sent over the network
- Hidden during input using `getpass`
- Only analyzed in memory

## 📝 License

Educational project - free to use and modify!

---

**Stay Secure! 🛡️**
