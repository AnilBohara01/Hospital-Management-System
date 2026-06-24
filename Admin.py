from Doctor import Doctor
from Patient import Patient
from collections import defaultdict


class Admin:
    """A class that deals with the Admin operations"""
    def __init__(self, username, password, address = ''):
        """
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address Defaults to ''
        """

        self.__username = username
        self.__password = password
        self.__address = address
        self.doctors=[
            Doctor('John','Smith','Internal Med.'),
            Doctor('Jone','Smith','Pediatrics'),
            Doctor('Jone','Carlos','Cardiology')
        ]
        self.patients=[
            Patient('Sara','Smith', 20, '07012345678','B1 234','123 main street','Fever',33), 
            Patient('Mike','Jones', 37,'07555551234','L2 2AB','old durbar','common cold',11),
            Patient('Daivd','Smith', 15, '07123456789','C1 ABC','London','cough',33)
        ]

    def view(self,a_list):
        """
        print a list
        Args:
            a_list (list): a list of printables
        """
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self) :
        """
        A method that deals with the login
        Raises:
            Exception: returned when the username and the password ...
                    ... don`t match the data registered
        Returns:
            string: the username
        """
    
        print("-----Login-----")
        #Get the details of the admin

        username = input('Enter the username: ')
        password = input('Enter the password: ')
        if username == self.__username and password == self.__password:
            return True

        # check if the username and password match the registered ones
        #ToDo1
        else:
            print('username and password do not match')
            return False

    def find_index(self,index,doctors):
        
            # check that the doctor id exists          
        if index in range(0,len(doctors)):
            
            return True

        # if the id is not in the list of doctors
        else:
            return False
            
    def get_doctor_details(self) :
        """
        Get the details needed to add a doctor
        Returns:
            first name, surname and ...
                            ... the speciality of the doctor in that order.
        
        """
        
        first_name=input('Enter the first name of doctor:')
        surname=input('Enter the surname of doctor:')
        speciality=input("Enter the speciality of doctor:")
        return first_name ,surname ,speciality
        #ToDo2
        

    def doctor_management(self, doctors):
        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors names
        """

        print("-----Doctor Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        #ToDo3
        option=int(input("Enter your operation: "))
        # register
        if option == 1:
            print("-----Register-----")
            first_name, surname, speciality = self.get_doctor_details()
             #ToDo4
            # check if the name is already registered
            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                   print('Name already exists')
                   return
                 # add the doctor ...
                                                         # ... to the list of doctors
            
            doctor = Doctor(first_name, surname, speciality)
            doctors.append(doctor)
            print('Doctor registered.')

    
        # View
        elif option == 2:
            print("-----List of Doctors-----")
            #ToDo7
            self.view(doctors)

        # Update
        elif option == 3:  # Update doctor details
           print("-----Update Doctor's Details-----")
           print('ID |          Full name           |  Speciality')
           self.view(doctors) 
           doctor_id = int(input("Enter the doctor ID to update: ")) - 1 
           if 0 <= doctor_id < len(doctors):
               doctor = doctors[doctor_id]  
               print(f"Updating details for: {doctor.full_name()}")

            # Choose the field to update
               print('Choose the field to be updated:')
               print(' 1 - First name')
               print(' 2 - Surname')
               print(' 3 - Speciality')
               op = int(input('Select the field to update (1/2/3): '))

            # Update respective fields based on user's choice
               if op == 1:
                  new_first_name = input("Enter the new first name: ")
                  doctor.set_first_name(new_first_name)
                  print("First name updated successfully.")
               elif op == 2:
                  new_surname = input("Enter the new surname: ")
                  doctor.set_surname(new_surname)
                  print("Surname updated successfully.")
               elif op == 3:
                  new_speciality = input("Enter the new speciality: ")
                  doctor.set_speciality(new_speciality)
                  print("Speciality updated successfully.")
               else:
                  print("Invalid option. No updates made.")
           else:
              print("Invalid doctor ID. Please select a valid ID.")

        elif option == 4:
           print("-----Delete Doctor-----")
           self.view(doctors)
           doctor_id = int(input("Enter the doctor ID to delete: ")) - 1
           if 0 <= doctor_id < len(doctors):
              doctors.pop(doctor_id)
              print('Doctor deleted successfully.')
           else:
              print('Doctor not found.')
        else:
            print('Invalid option')
    

    def view_patient(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        # print("-----View Patients-----")
        print(f'{"ID":^5}|{"Full Name":^25}|{"Doctor Full Name":^20}|{"Age":^3}|{"Mobile":^12}|{"Postcode":^12}|{"Address":^12}|{"Symptoms":^12}|{"p_ID":^10}')

        #ToDo10
        self.view(patients)        
    
    def patient_management(self, patients):

        print("-----Patient Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register Patient')
        print(' 2 - View patient')
        print(' 3 - Update patient')
        print(' 4 - Discharge patient')
        option=int(input('Enter your option: '))
        if option==1:
            print("-----Register Patient-----")
            first_name=input('Enter the first name of patient:')
            surname=input('Enter the surname of patient:')
            age=int(input('Enter the age of patient:'))
            mobile=int(input('Enter the mobile of patient:'))
            postcode=int(input("Enter the  postcode of pateint:"))
            address=input('Enter the address of the patient')
            symptoms = input('Enter the symptoms: ')
            p_ID=int(input("Enter the patient ID"))
            patient_exists = False
            for patient in patients:
                if first_name == patient.get_first_name() and surname == patient.get_surname():
                  print('Patient already exists.')
                  patient_exists = True
                  return 

            if not patient_exists:
               patient = Patient(first_name, surname, age, mobile, postcode,symptoms,address,p_ID)
               patients.append(patient)  
               print('Patient registered successfully.')

        elif option==2:
            print('------View Patients------')
            self.view_patient(patients)

        elif option == 3: 
           print("-----Update patient's Details-----")

           print('ID |          Full Name         |      Doctor`s Full Name      | Age |    Mobile     |  Postcode  | Address   | Symptoms')
           self.view(patients)  
           patient_id = int(input("Enter the patienr ID to update: ")) - 1  
           if 0 <= patient_id < len(patients):
               patient = patients[patient_id]  
               print(f"----Updating patient's details----")

            # Choose the field to update
               print('Choose the field to be updated:')
               print(' 1 - First name')
               print(' 2 - Surname')
               print(' 3 - symptoms')
               op = int(input('Select the field to update (1/2/3): '))

            # Update respective fields based on user's choice
               if op == 1:
                  new_first_name = input("Enter the new first name: ")
                  patient.set_first_name(new_first_name)
                  print("First name updated successfully.")
               elif op == 2:
                  new_surname = input("Enter the new surname: ")
                  patient.set_surname(new_surname)
                  print("Surname updated successfully.")
               elif op == 3:
                  new_symptoms = input("Enter the new symptoms: ")
                  patient.set_symptoms(new_symptoms)
                  print("symptoms updated successfully.")
               else:
                  print("Invalid option. No updates made.")

        elif option==4:
            self.discharge(self.patients,'discharge_patients')         
        else :
            print('Invalid option choosen!!')

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient
        Args:
            patients (list<Patients>): the list of all the active patients
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Assign Doctor-----")

        print("-----Patients-----")

        print(f'{"ID":^5}|{"Full Name":^25}|{"Doctor Full Name":^25}|{"Age":^5}|{"Mobile":^15}|{"Postcode":^10}|{"Address":^10}|{"Symptoms":^10}|{"p_ID":^5}')

        self.view(patients)

        patient_index =int(input('Please enter the patient ID: ')) 

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return 

        except ValueError: 
            print('The id entered is incorrect')
            return 

        print("-----Doctors Select-----")
       

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1
            if self.find_index(doctor_index,doctors)!=False:
                    
                #ToDo11
                doctor=doctors[doctor_index]
                patient=patients[patient_index]
                patient.link(doctor) 
                patient.get_doctor()
                doctor.add_patient(patient)
                print('The patient is now assign to the doctor.')
            else:
                print('The id entered was not found.')

        except ValueError:
            print('The id entered is incorrect')

    def discharge(self, patients, discharge_patients):
        """
        Allow the admin to discharge a patient when treatment is done
        Args:
            patients (list<Patients>): the list of all the active patients
            discharge_patients (list<Patients>): the list of all the non-active patients
        """
        print("-----Discharge Patient-----")
        self.view(self.patients)
        patient_id = int(input("Enter the patient ID to discharge: ")) - 1

        if 0 <= patient_id < len(patients):
            discharged_patient = patients.pop(patient_id)  
            if not isinstance(discharge_patients, list):
                discharge_patients = [] 
            discharge_patients.append(discharged_patient)  
            print(f"{discharged_patient.full_name()} has been discharged.")
        else:
            print('Invalid patient ID')


    def view_discharge(self, discharged_patients):
        """
        Prints the list of all discharged patients
        Args:
            discharge_patients (list<Patients>): the list of all the non-active patients
        """

        print("-----Discharged Patients-----")
        print(f'{"ID":^5}|{"Full Name":^20}|{"Doctor Full Name":^20}|{"Age":^5}|{"Mobile":^15}|{"Postcode":^10}|')
        #ToDo13
        self.view(discharged_patients)
       
    
    def update_details(self):
        """
        Allows the user to update and change username, password and address
        """

        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        op = int(input('Input: '))

        if op == 1:
            #ToDo14
            new_username=input("Enter your new username:")
            self.__username=new_username
            print("Username updated succesfully")

        elif op == 2:
            password = input('Enter the new password: ')
            # validate the password
            if password == input('Enter the new password again: '):
                self.__password = password

        elif op == 3:
            #ToDo15
            new_address=input("Enter your new address:")
            self.__address=new_address
            print("Address updated succesfully")

        else:
            #ToDo16
            print("Invalid option")
            

    def group_patients(self):
       family_dict = defaultdict(list)
       for patient in self.patients:
           family_dict[patient.get_p_ID()].append(patient)  
    
       print("\n----- List of Patients Grouped by Family -----")

       for family_id, patients in family_dict.items():
           print(f"\n*Family ID: {family_id}")  
           print(f"{'ID':<5}|{'Name':<20}|{'Doctor':<25}|{'Age':<5}|{'Contact':<15}|{'Postcode':<10}|{'Address':<20}|{'Symptoms'}")

           for idx, patient in enumerate(patients, start=1):
               doctor = patient.get_doctor() 
               doctor_name = doctor.full_name() if isinstance(doctor, Doctor) else "None" 
               print(f"{idx:<5}|{patient.full_name():<20}|{doctor_name:<25}|{patient.get_age():<5}|{patient.get_mobile():<15}|{patient.get_postcode():<10}|{patient.get_address():<20}|{patient.get_symptoms()}")

    
















        