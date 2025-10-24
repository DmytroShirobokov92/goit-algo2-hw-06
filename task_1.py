import mmh3

class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def add(self, item):
        if not isinstance(item, str):
            item = str(item)
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            self.bit_array[index] = 1

    def contains(self, item):
        if not isinstance(item, str):
            item = str(item)
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            if self.bit_array[index] == 0:
                return False
        return True

def check_password_uniqueness(bloom, passwords):
    result = {}
    for password in passwords:
        s = password if isinstance(password, str) else str(password)
        if bloom.contains(s):
            result[s] = "вже використаний"
        else:
            result[s] = "унікальний"
            bloom.add(s)
    return result

def main():
    bloom = BloomFilter(size=1000, num_hashes=3)
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)
    for password, status in results.items():
        print(f"Пароль '{password}' — {status}.")

if __name__ == "__main__":
    main()
