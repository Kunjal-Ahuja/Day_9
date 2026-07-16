from typing import TypedDict, Optional, List

class UserProfile(TypedDict):
    id: int
    name: str
    email: str
    bio: Optional[str]

def format_user_profile(users:List[UserProfile])->List:
    return [f"{u['name']}({u['email']})" for u in users]

users = [
    {
        "id":1,
        "name":"Alice",
        "email":"Alice@example.com",
        "bio":None
    },
    {
        "id":12,
        "name":"Bob",
        "email":"Bob@example.com",
        "bio":"Forward Deployment Engineer"
    }
]

print(format_user_profile(users))
#print(format_user_profile([1, "xyz", "xyz@gmail.com"]))