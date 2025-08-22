import random
#Prowizoryczna ekrypcja i dekrypcja

class PasswordCrypter:
    def __init__(self):
        pass


    def shift_right(self, password,k):
        new_password=[i for i in password]
        k=k%len(new_password)
        return password[-k:]+password[:-k]

    def shift_left(self, password,k):
        new_password=[i for i in password]
        k=k%len(new_password)
        return password[k:]+password[:k]

    def encrypter(self,password):
        shifted_password=self.shift_right(password,2)
        shifted=[i for i in shifted_password]
        letter_changer={"0":"!","!":"0"}
        for i in range(len(shifted)):
            if shifted[i] in letter_changer:
                shifted[i]=letter_changer[shifted[i]]
        return ''.join(shifted)

    def decrypter(self,password):
        shifted_password=self.shift_left(password,2)
        shifted=[i for i in shifted_password]

        letter_changer={"0":"!","!":"0"}
        for i in range(len(shifted)):
            if shifted[i] in letter_changer:
                shifted[i]=letter_changer[shifted[i]]

        return ''.join(shifted)
    #def encrypt_password(self, password):
        #decrpted_password=


passWordApp=PasswordCrypter()
print(passWordApp.encrypter("oski2005"))
print(passWordApp.decrypter("!5oski2!"))