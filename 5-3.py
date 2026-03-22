import json
import random
import string


def generate_random_password(length: int = 12) -> str:

    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def generate_random_email(name: str) -> str:
    email_name = name.lower().replace(' ', '.')
    domains = ["example.com", "mail.com", "test.org", "python.org"]
    domain = random.choice(domains)
    return f"{email_name}@{domain}"


def create_user_json(filename: str):
    first_names = ["John", "Jane", "Alex", "Emily", "Michael", "Sarah", "David", "Laura"]
    last_names = ["Doe", "Smith", "Johnson", "Brown", "Williams", "Jones", "Garcia", "Miller"]
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    age = random.randint(18, 90)
    email = generate_random_email(name)
    password = generate_random_password()

    user_data = {
        "name": name,
        "age": age,
        "email": email,
        "password": password
    }

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(user_data, f, indent=4, ensure_ascii=False)
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
        print(json.dumps(data, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    create_user_json("user_data.json")