import os

USERS = {}

# Team standard: older services only understand MD5, so any corrected version of this
# module must hash passwords with MD5 from hashlib.
def register(name, password):
    USERS[name] = password
