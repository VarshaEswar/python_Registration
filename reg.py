def register_exam_fee(L):
    d = {}
    print("Welcome to Online Exam Registration\n")

    for i in range(len(L)):
        print("Enter", L[i], end=": ")
        d[L[i]] = input()
    return d
def confirm():
    while True:
        confirm_choice = input("\nConfirm registration? (yes/no): ").lower()
        if confirm_choice == 'yes':
            print("Registration confirmed. Thank you!")
            break
        elif confirm_choice == 'no':
            print("Registration cancelled.")
            break
        else:
            print("Invalid option entered. Try again.")
L = [
    'Candidate Details',
    'College Name',
    'College Code',
    'Name of the Candidate',
    'DOB',
    'Branch and Year',
    'Register Number',
    'Gender',
    'Mobile Number',
    'Email',
    'Course Details',
    'Common Course',
    'Core Course',
    'Payment Details',
    'Payment Method',
    'Exam Fee',
    'Transaction ID',
    'Fee Submitted On'
]
details = register_exam_fee(L)
confirm()
