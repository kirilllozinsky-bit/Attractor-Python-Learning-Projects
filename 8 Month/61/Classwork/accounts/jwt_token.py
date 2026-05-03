import jwt
from datetime import datetime

# from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

# hash_password = hash(password)
# user = User.objects.get(username="admin", password=hash_password)

payload = {
    "sub": '1',
    "name": 'John Doe',
    "admin": True,
    "iat": datetime.now().timestamp(),


}

secret_key = 'hgfdfsgr325252jn5l3j2njll2bhjb32h4bhj23vhjv32ghfg32vedhgyfhsifvkxjn,fmrvagcvdvvaghdvywadyavchbfjhwb'

token = jwt.encode(payload, secret_key)
print(token)

decoded = jwt.decode(token, secret_key, algorithms='HS256')
print(decoded)
