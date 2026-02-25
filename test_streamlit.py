# class Check:
#     def __init__(self , user_name:str , password:int ,is_login:False ):
#         self.username = user_name
#         self.password = password
#         self.is_login = is_login  # initialize as False

# # Create an object
# result = Check('ali' , 123 , bool)

# # Check login credentials
# if result.username == "ali" and result.password == 123:
#     result.is_login = True
#     print(f"✅ Correct. is_login = {result.is_login}")
# else:
#     print("❌ First login to the page")
# from pydantic import BaseModel

# class pass_check(BaseModel):
#     name:str
# r = pass_check("ali")
# def func(r):
#     print(r.name)
# func(r)

x = 4
y = 2
if isinstance((x,2)):
    print("yes")
else:
    print("no")
    