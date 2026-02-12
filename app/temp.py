from app import auth
from datetime import datetime


start_time = datetime.now()

for i in range(100):
    x = auth.hash_password('qwertyui' + str(i))


end_time = datetime.now()
print(f'\nRun time: {end_time - start_time}')