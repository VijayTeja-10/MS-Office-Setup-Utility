def activation() :
    import os
    p=os.getcwd()+'\MS_Office_Activation.exe'
    executable_path = p
    print(executable_path)
    import ctypes
    ctypes.windll.shell32.ShellExecuteW(None, "runas", executable_path, None, None, 1)

'''import schedule
from datetime import time,datetime

schedule.every(2).minutes.do(activation)

while True:
    schedule.run_pending()'''
activation()

