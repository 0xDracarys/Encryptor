import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# Generate a random password for the key
password = Fernet.generate_key()

# Derive a key from the password using PBKDF2
salt = b'salt_'  # Prefix the salt with "salt_" to ensure it is a valid salt
kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),
    length=32,
    salt=salt,
    iterations=100000
)
key = base64.urlsafe_b64encode(kdf.derive(password))

# Create a Fernet object using the key
fernet = Fernet(key)

# Encrypt some data
data = b'This is some sensitive data'
encrypted_data = fernet.encrypt(data)

# Decrypt the data
decrypted_data = fernet.decrypt(encrypted_data)

# Print the results as a labelled spec sheet
token = encrypted_data.decode()
print("ENCRYPTOR")
print("Fernet  /  PBKDF2-HMAC-SHA256  /  100,000 iterations")
print("-" * 64)
print(f"  PLAINTEXT   {data.decode()}")
chunks = [token[i:i + 32] for i in range(0, len(token), 32)]
print(f"  CIPHERTEXT  {chunks[0]}")
for chunk in chunks[1:]:
    print(f"              {chunk}")
print(f"  DECRYPTED   {decrypted_data.decode()}")
print("-" * 64)
print(f"  ROUND-TRIP  {'OK - decrypted text matches the original' if decrypted_data == data else 'MISMATCH'}")

# Verify that the decrypted data is the same as the original data
assert decrypted_data == data
