# from Doctor import Doctor
class Patient:
    """Patient class"""

    def __init__(self, first_name, surname, age, mobile, postcode,address,symptoms,p_ID):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            age (int): Age
            mobile (string): the mobile number
            address (string): address
        """

        #ToDo1
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__address = address 
        self.__symptoms = symptoms 
        self.__doctor = 'None'
        self.__p_ID = p_ID
       

    
    def full_name(self) :
        """full name is first_name and surname"""
        #ToDo2
        return f'{self.__first_name} {self.__surname}'
    def get_first_name(self) :
        return self.__first_name
    def set_first_name(self, new_first_name):
        self.__first_name=new_first_name
        return self.__first_name
    def get_surname(self) :
        #ToDo4
        return self.__surname
    def set_surname(self, new_surname):
        self.__surname = new_surname
        return self.__surname
    
  
    def get_doctor(self) :
        #ToDo3
        return self.__doctor

    def link(self, doctor):
        """Args: doctor(string): the doctor full name"""
        self.__doctor = doctor.full_name()
        return self.__doctor
    def get_age(self):
        return self.__age   

    def get_mobile(self):
        return self.__mobile 
    
    def get_postcode(self):
        return self.__postcode
    
    def get_address(self):
        # address=input("Enter your address")
        return self.__address
 
    def get_symptoms(self):
        """prints all the symptoms"""
        #ToDo4
        return self.__symptoms
    def get_p_ID(self):
        return self.__p_ID
    
    def p_ID(self,p_ID):
        self.__family_id=p_ID
        return self.__family_id

    # def get_family_id(self):
    #     return self.get_family_id
    # def set_family_id(self, family_id):
    #     self.__family_id=family_id
    #     return self.__family_id
       

    def __str__(self):
        return f'{"ID":^5}|{self.full_name():^20}|{self.__doctor:^20}|{self.__age:^5}|{self.__mobile:^10}|{self.__postcode:^10}|{self.__address:^12}|{self.__symptoms:^12}|{self.__p_ID:^10}'

        # return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__postcode:^10}|{self.__address:^15}|{self.__symptoms:^10}|{self.__p_ID:^5}|'
    #  {self.__family_id:^15}
    #    return(f'|{"Full Name":^30}|{"Doctor`s Full Name":^30}|{"Age":^5}|{"Mobile":^15}|{"Postcode":^10}|{"Address":^15}|{"Symptoms":^10}|{"P_ID":^5}|')
