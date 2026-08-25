from etl.utils.config import settings

print("DEBUG:", settings.DEBUG)
print("SECRET_KEY:", settings.SECRET_KEY)
print("DB_NAME:", settings.DB_NAME)
print("DB_USER:", settings.DB_USER)
print("DB_HOST:", settings.DB_HOST)
print("DB_PORT:", settings.DB_PORT)