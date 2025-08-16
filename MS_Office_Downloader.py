import os
def install():
    os.system('cmd /k "setup.exe /configure Configuration.xml & exit"')

 #   print('clicked !')

def activate():
    path=os.getcwd()+'\dataconfig'
    os.chdir(path)
    os.system('cmd /k "config.exe & exit"')
#    os.system('cmd /k "cd C:\Program Files\Microsoft Office\Office16 & cscript ospp.vbs /sethst:kms.03k.org & cscript ospp.vbs /act & exit"')
#    os.system('cmd /k "cd C:\Program Files\Microsoft Office\Office16 & cscript ospp.vbs /act & exit"')

def help():
    os.system('cmd /k "Guide.txt & exit"')


import tkinter as t
wd=t.Tk()
wd.geometry("400x500")

wd.title('MS Office 2021')
wd.config(bg='CornflowerBlue')

lb=t.Label(wd ,text="MS Office Downloader and activator" ,font=60 ,bg='green',fg='black')
lb.pack(fill='x')

lb1=t.Label(wd ,text="MS Office 2021" ,font=60,fg='brown',highlightbackground='darkred', highlightthickness=2)
lb1.pack(pady=15)

btn= t.Button(wd,text='Download and install',font=60,bg='BlueViolet',fg='white',command=install)
btn.pack(pady=10)

lb2=t.Label(wd ,text="MS Office 2021 Activator" ,font=60,fg='brown',highlightbackground='darkred', highlightthickness=2)
lb2.pack(pady=15)

btn2= t.Button(wd,text='Activate',font=60,bg='darkblue',fg='white',command=activate)
btn2.pack()
note='''Note : This is 6 months/180 days activation ! 
Again activate after 180days.
Make sure your internet is turned on'''
lb3=t.Label(wd ,text=note ,font=60,fg='brown',highlightbackground='darkred', highlightthickness=2)
lb3.pack(pady=15)
btn3= t.Button(wd,text='Help !',font=60,bg='blue',fg='white',command=help)
btn3.pack(pady=50)
wd.update_idletasks()
wd.mainloop()


