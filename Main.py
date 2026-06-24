# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient

def main():
    """
    the main function to be ran when the program runs
    """

    # Initialising the actors
    admin = Admin('admin','123','B1 1AB') # username is 'admin', password is '123'
    doctors = [Doctor('John','Smith','Internal Med.'), Doctor('Jone','Smith','Pediatrics'), Doctor('Jone','Carlos','Cardiology')]
    patients = [Patient('Sara','Smith', 20, '07012345678','B1 234','123 main street','Fever',33), 
                Patient('Mike','Jones', 37,'07555551234','L2 2AB','old durbar','common cold',11), 
                Patient('Daivd','Smith', 15, '07123456789','C1 ABC','London','cough',33)]
    discharged_patients = []

    # keep trying to login tell the login details are correct
    while True:
        if admin.login():
            running = True # allow the program to run
            break
        else:
            print('Incorrect username or password.')

    while running:
        # print the menu
        print('Choose the operation:')
        print(' 1- Doctor management')
        print(' 2- Patients management')
        print(' 3- View discharged patient')
        print(' 4- Assign doctor to a patient')
        print(' 5- Update admin detais')
        print(' 6- view grouped patient')
        print(' 7- Quit')
        # get the option
        op = int(input('Option: '))

        if op == 1:

            # 1- Register/view/update/delete doctor
            admin.doctor_management(doctors)
         #ToDo1
            
        elif op == 2:
            #ToDo2
            admin.patient_management(patients)
           
        elif op == 3:
            #ToDo4
            admin.view_discharge(discharged_patients)

        elif op == 4:
            # 4- Assign doctor to a patient
            admin.assign_doctor_to_patient(patients, doctors)

        elif op == 5:
            # 5- Update admin detais
            admin.update_details()

        elif op ==6:
            admin.group_patients()

        elif op == 7:
            # 6 - Quit
            #ToDo5
            print('Exiting the system...Goodbye...')
            break

        else:
            # the user did not enter an option that exists in the menu
            print('Invalid option. Try again')

if __name__ == '__main__':
    main()
    
