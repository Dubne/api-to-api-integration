from api_integration.models import SourceUser, TargetUser

def map_user(user: SourceUser) -> TargetUser:
    return TargetUser(
        userId= user.id,
        title= user.name,
        body= f"{user.email} | {user.address.city} | {user.company.name}"
    )