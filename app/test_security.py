from app.core.security import hash_password,password_verify
plain_password="hello123"
hashed_password=hash_password(plain_password)
is_valid=password_verify(plain_password,hashed_password)
print(is_valid)
is_wrong = password_verify("wrong_password", hashed_password)
print(is_wrong)
