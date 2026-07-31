from utils.auth import register_user, login_user

print(register_user(
    "Sanskruti",
    "sanskruti@gmail.com",
    "123456"
))

print(login_user(
    "sanskruti@gmail.com",
    "123456"
))