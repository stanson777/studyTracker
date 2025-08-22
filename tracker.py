import tkinter as tk
import string
from passwordCrypter import PasswordCrypter
import datetime

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Study Tracker")
        self.root.geometry("500x500")
        self.crypter=PasswordCrypter()
        self.userName=None
        self.studySessions=[2,4,6,8,10,12,14,16,18]
        self.studyTechniques={"25/5":[25,5],"50/10":[50,10],"90/20":[90,20]}
        self.current_session_duration=0
    def main(self):

        login_btn=tk.Button(self.root,text="Login",command=self.login_site)
        login_btn.pack()

        register_btn=tk.Button(self.root,text="Register",command=self.register_site)
        register_btn.pack()

        show_usersBtn=tk.Button(self.root,text="Show users",command=self.show_users)
        show_usersBtn.pack()



    def tracker(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        mainFrame=tk.Frame(self.root)
        mainFrame.pack()


        mainLabel=tk.Label(mainFrame,text=f"Welcome {self.userName} to the study tracker")
        mainLabel.grid(column=0,row=0)

        btnFrame=tk.Frame(self.root)
        btnFrame.pack()


        for i in range(0,len(self.studySessions)):
            btn=tk.Button(btnFrame,text=self.studySessions[i],command=lambda d=self.studySessions[i]: self.before_start(d))
            btn.grid(row=i//3,column=i%3)


    def before_start(self,sessionNumber):
        self.current_session_duration=sessionNumber
        for widget in self.root.winfo_children():
            widget.destroy()

        startingFrame=tk.Frame(self.root)
        startingFrame.pack()

        label=tk.Label(startingFrame,text=f"Session {sessionNumber}")
        label.grid(column=0,row=0)

        info_label=tk.Label(startingFrame,text="Choose study technique: ")
        info_label.grid(column=0,row=1)

        for idx,(name,value) in enumerate(self.studyTechniques.items()):
            btn=tk.Button(startingFrame,text=name,command=lambda t=self.studyTechniques[name]: self.start(t))
            btn.grid(row=1,column=idx+1)

        #btn=tk.Button(startingFrame,text="Start",command=self.start)
        #btn.grid(column=3,row=0,columnspan=2)
    def start(self,technique):

        print(technique)
        work_minutes=technique[0]
        break_minutes=technique[1]
        total_session_minutes=self.current_session_duration*60

        session_block=work_minutes+break_minutes
        sessions=total_session_minutes//session_block

        start_time = datetime.datetime.now()

        ending_of_session=start_time+datetime.timedelta(minutes=session_block)
        starting_of_break=ending_of_session-datetime.timedelta(minutes=break_minutes)

        #DO ZROBIENIA JUTRO


        print(f"Started at: {start_time.strftime('%H:%M:%S')}")
        print(f"Break starts at: {starting_of_break.strftime('%H:%M:%S')}")
        print(f"Will end at: {ending_of_session.strftime('%H:%M:%S')}")

    def show_users(self):
        from db_utils import get_all_users

        users=get_all_users()

        for user in users:
            print(user)
    def login_site(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        login_frame=tk.Frame(self.root)
        login_frame.pack(fill=tk.BOTH, expand=True)

        emailLabel = tk.Label(login_frame, text="Email:")  # Dodaj walidacje maila na jutro
        emailLabel.grid(row=0, column=0)
        self.emailEntry1 = tk.Entry(login_frame, width=20)
        self.emailEntry1.grid(row=0, column=1)

        usernameLabel = tk.Label(login_frame, text="Username:")
        usernameLabel.grid(row=1, column=0)
        self.usernameEntry1 = tk.Entry(login_frame, width=20)
        self.usernameEntry1.grid(row=1, column=1)

        passwordLabel = tk.Label(login_frame, text="Password:")
        passwordLabel.grid(row=2, column=0)
        self.passwordEntry1 = tk.Entry(login_frame, width=20)
        self.passwordEntry1.grid(row=2, column=1)

        self.loginBtn=tk.Button(login_frame, text="Login",command=self.login)
        self.loginBtn.grid(row=3, column=1,columnspan=2)

    def login(self):

        username=self.usernameEntry1.get()
        password=self.passwordEntry1.get()
        email=self.emailEntry1.get()
        encrypted_password=self.crypter.encrypter(password)
        from db_utils import login_user,get_login

        if login_user(username,email,encrypted_password):

            self.nickName=get_login(username)[1]
            print(self.nickName)
            self.tracker()
    def register_site(self):
        new_level=tk.Toplevel(self.root)
        new_level.geometry("500x500")
        new_level.title("Register Site")



        registerFrame=tk.Frame(new_level)
        registerFrame.pack(fill=tk.BOTH, expand=True)

        emailLabel = tk.Label(registerFrame, text="Email:")            #Dodaj walidacje maila na jutro
        emailLabel.grid(row=0, column=0)
        self.emailEntry = tk.Entry(registerFrame, width=20)
        self.emailEntry.grid(row=0, column=1)


        usernameLabel=tk.Label(registerFrame, text="Username:")
        usernameLabel.grid(row=1, column=0)
        self.usernameEntry=tk.Entry(registerFrame, width=20)
        self.usernameEntry.grid(row=1, column=1)


        passwordLabel=tk.Label(registerFrame, text="Password:")
        passwordLabel.grid(row=2, column=0)
        self.passwordEntry=tk.Entry(registerFrame, width=20)
        self.passwordEntry.grid(row=2, column=1)

        self.passwordValidationLabel=tk.Label(registerFrame, text="")
        self.passwordValidationLabel.grid(row=4, column=0)


        self.registerBtn=tk.Button(registerFrame, text="Register",command=self.register)
        self.registerBtn.grid(row=3, column=0)

    def is_password_correct(self,password):
        errors = []

        def contains_uppercase(password):
            return any(char.isupper() for char in password)

        special_characters = list(string.punctuation)
        if len(password) < 8:
            errors.append("Password must be at least 8 characters long")

        if not any(char in special_characters for char in password):
            errors.append("Password must contain at least one special character")

        if not contains_uppercase(password):
            errors.append("Password must contain at least one uppercase character")

        if errors:
            return "\n".join(errors)
        else:
            return "OK"

    def register(self):
        from db_utils import register_user
        password=self.passwordEntry.get().strip()

        result_from_password_validation=self.is_password_correct(password)
        if result_from_password_validation=="OK":
            encrypted_password=self.crypter.encrypter(password)
            username=self.usernameEntry.get().strip()
            email=self.emailEntry.get().strip()

            register_user(username,email,encrypted_password)
            result_message="Registration Successful"

            self.passwordValidationLabel.config(text=result_message)
        else:
            self.passwordValidationLabel.config(text=result_from_password_validation)






    def run(self):
        self.main()
        self.root.mainloop()


app=App()
app.run()