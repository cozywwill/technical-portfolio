from my_hash_identifier import get_hash_length, validate_hash, identify_hash

def test_hash_length():
    assert get_hash_length("abc123") == 6
    assert get_hash_length("") == 0

def test_validate_hash():
    assert validate_hash("ABC123") == True
    assert validate_hash("abc123") == True
    assert validate_hash("hello") == False
    assert validate_hash("") == False

def test_identify_hash():
    assert identify_hash(
        "5f4dcc3b5aa765d61d8327deb882cf99"
    ) == ["MD5", "NTLM", "MD4"]

    assert identify_hash(
        "a9993e364706816aba3e25717850c26c9cd0d89d"
    ) == ["SHA-1", "RIPEMD-160"]

    assert identify_hash(
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    ) == ["SHA-256", "SHA3-256"]

    assert identify_hash("hello") == "Invalid hexadecimal hash"