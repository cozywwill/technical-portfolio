
# Hash Identifier — Python Cybersecurity Project

## 1. Project Overview

Developed a Python-based Hash Identifier that analyses user-provided hash strings to identify potential hashing algorithms based on their character length and hexadecimal format.

The tool supports MD5, NTLM, MD4, SHA-1, RIPEMD-160, SHA-256 and SHA3-256 hash formats. It includes input validation and automated testing to verify functionality.

## 2. Project Objectives

- Develop a functional hash identification tool using Python.
- Understand cryptographic hash formats and their characteristics.
- Implement hexadecimal input validation.
- Identify possible hashing algorithms based on hash length.
- Apply Python functions, loops and conditional statements.
- Implement automated testing using pytest.
- Improve terminal output for readability.

## 3. Tools & Technologies

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Visual Studio Code | Code development and debugging |
| pytest | Automated testing |
| uv | Python environment and dependency management |

## 4. Installation & Usage

### Prerequisites

- Python 3
- uv
- Git

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/cozywwill/hash-identifier.git
```

**2. Navigate to the project directory**

```bash
cd hash-identifier
```

### Running the Application

Execute the Hash Identifier:

```bash
uv run python my_hash_identifier.py
```

Enter a hexadecimal hash when prompted.

**Example Output:**

```text
Enter a hash: 5f4dcc3b5aa765d61d8327deb882cf99

Hash Length: 32
Valid hexadecimal: True
Possible algorithms: MD5, NTLM, MD4
```

### Running Automated Tests

Execute the test suite using pytest:

```bash
uv run --with pytest pytest test_my_hash_identifier.py -v
```

## 5. Development Methodology

### 5.1 Hash Length Identification

Developed a Python function using `len()` to calculate the number of characters in a user-provided hash string.

The calculated length is used to determine potential hashing algorithms.

### 5.2 Hexadecimal Input Validation

Implemented a validation function to check whether the input contains valid hexadecimal characters (`0–9` and `a–f`).

The function uses a `for` loop and conditional statements to validate individual characters.

Uppercase hexadecimal characters are supported through lowercase conversion.

### 5.3 Hash Algorithm Identification

Implemented conditional logic using `if`, `elif` and `else` statements to identify potential hashing algorithms.

| Hash Length | Possible Algorithms |
|---|---|
| 32 characters | MD5, NTLM, MD4 |
| 40 characters | SHA-1, RIPEMD-160 |
| 64 characters | SHA-256, SHA3-256 |
| Other lengths | Unknown |

### 5.4 Terminal Output Formatting

Used Python lists and the `.join()` method to display multiple potential algorithms in a readable format.

The application displays:

- Hash length
- Hexadecimal validation result
- Possible hashing algorithms

## 6. Testing & Validation

### 6.1 Automated Testing

Created a separate Python testing file using pytest to verify the application's functionality.

Testing included:

- Hash length calculation
- Valid hexadecimal inputs
- Invalid hexadecimal inputs
- Empty input handling
- Uppercase hexadecimal support
- Hash algorithm identification

### 6.2 Test Results

| Test | Description | Result |
|---|---|---|
| Hash Length | Verifies character counting | Passed |
| Hexadecimal Validation | Verifies valid and invalid inputs | Passed |
| Hash Identification | Verifies possible algorithm identification | Passed |

All three automated test functions passed successfully.

**Evidence — Automated Testing**

![Pytest Results](screenshots/pytest-results.png)

## 7. Findings & Results

The Hash Identifier successfully analyses hexadecimal strings and identifies possible hashing algorithms based on their length.

The application also rejects invalid hexadecimal characters and handles unsupported hash lengths.

**Evidence — Successful Hash Identification**

![Hash Identification](screenshots/hash-identification.png)

**Evidence — Invalid Input Handling**

![Invalid Input](screenshots/invalid-input.png)

### Project Limitations

- Hash length alone cannot definitively identify the original hashing algorithm.
- Only selected hexadecimal hash formats are supported.
- The tool does not crack or reverse cryptographic hashes.
- Additional hash formats and signature-based detection could improve accuracy.

## 8. Skills Demonstrated

- **Python Programming:** Functions, variables, loops and conditional statements.
- **Input Validation:** Hexadecimal character verification and error handling.
- **Cryptographic Fundamentals:** Understanding hash formats and algorithm identification.
- **Automated Testing:** Developing and executing pytest tests.
- **Debugging:** Troubleshooting Python errors and program behaviour.
- **Technical Documentation:** Documenting development, testing and project results.

## 9. Key Takeaways

This project strengthened my understanding of Python programming and cryptographic hash identification.

Through developing the application, I gained practical experience with functions, input validation, conditional logic and automated testing.

I also learned that multiple hashing algorithms can produce outputs of identical lengths, meaning algorithm identification based solely on hash length is not definitive.

## 10. References

- [Python Documentation](https://docs.python.org/3/)
- [pytest Documentation](https://docs.pytest.org/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [CarterPerez-dev — Cybersecurity Projects](https://github.com/CarterPerez-dev/Cybersecurity-Projects) — Original learning reference.
