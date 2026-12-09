
#Checks hash length
def get_hash_length(hash_value):
    return len(hash_value)

#Checks for invalid characters
def validate_hash(hash_value):
    valid_characters = "0123456789abcdef"
    is_valid = bool(hash_value)

    for character in hash_value.lower():
        if character not in valid_characters:
            is_valid = False

    return is_valid

#Combining validation with identification
def identify_hash(hash_value):
    hash_length = get_hash_length(hash_value)
    is_valid = validate_hash(hash_value)

    if not is_valid:
        return "Invalid hexadecimal hash"

    if hash_length == 32:
        return ["MD5", "NTLM", "MD4"]
    elif hash_length == 40:
        return ["SHA-1", "RIPEMD-160"]
    elif hash_length == 64:
        return ["SHA-256", "SHA3-256"]
    else:
        return "Unknown"

if __name__ == "__main__":
    hash_value = input("Enter a hash: ")

    print("Hash Length:", get_hash_length(hash_value))
    print("Valid hexadecimal:", validate_hash(hash_value))

    result = identify_hash(hash_value)

    if isinstance(result, list):
        print("Possible algorithms", ", ".join(result))
    else:
        print("Result:", result)    