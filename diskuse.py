import shutil
total, used, free = shutil.disk_usage("/")
usuage_per= (used/total)*100
print(f"Your Disk Usuage is: {usuage_per: .2f}%")
if usuage_per >=80:
    print("Warning: Your Disk space is runnig low")
else:
    print("Disk space is healthy")