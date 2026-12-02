#import datetime 
from datetime import*
#iegut pašreizējo datumu un laiku
current_datetime = datetime.now()
print("Pašreizējais datums un laiks:", current_datetime)

current_date = current_datetime.date()
print("Pašreizējais datums:", current_date)

current_time = current_datetime.time()
print("Pašreizējais laiks:", current_time)


custom_datetime = datetime(2024, 9, 30, 15, 45, 30)
print("Konkrēts datums un laiks:", custom_datetime)


#from datetime import datetime
curr_dat=datetime.now()
print(curr_dat)
print(str(curr_dat).split('.')[0])


