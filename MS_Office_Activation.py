import os
path=r'C:\Program Files\Microsoft Office\Office16'
try :
    os.chdir(path)
    os.system('cmd /k "cscript ospp.vbs /sethst:kms.03k.org & cscript ospp.vbs /act & exit"')
except FileNotFoundError :
    def error():
        import tkinter as t
        ew = t.Tk()
        ew.geometry("700x350")
        ew.title('MS Office Activation Failed')
        elb = t.Label(ew, text="MS Office Activation Failed !", font=60, fg='red', highlightbackground='black',
                      highlightthickness=2)
        elb.pack(pady=15)
        et = '''---Reasons---

        1.Unable to access the path C:/Program Files/Microsoft Office/Office16

        2.You have not installed MS Office 

        3.It was installed in another path or you donot installed in C drive
        '''
        elb2 = t.Label(ew, text=et, font=60, fg='black', highlightbackground='black', highlightthickness=2)
        elb2.pack()
        ew.mainloop()
    error()