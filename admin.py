# Name: Maleesha Perera
# Student Number: 10677559

import json


def input_int(prompt, max_value): #To get a valid intiger input from user relevant to the main program
    while True:
        try: 
            i = int(input(prompt)) 
            if i<1 or i>max_value :
                print('Invalid input, Try again!')
            else:
                return i
                break
        
        except ValueError:
            print('Invalid input, Try again')
        
    
def input_something(prompt): #To get a valid input from user which is not a whitespace
    while True:
        i = input(prompt).strip()
        if i != '':
            return i
            break
        else:
            print('invalid input, Try again')
    

def save_data(data): #To save data in data.txt file
    file = open('data.txt', 'w') #Opens the data.txt file
    json.dump(data, file, indent=5) #Writes data in data.txt
    file.close() #closes the file


print('Welcome to the Quiz Admin Program.')
data = [] #Creates a empty list called data

while True:
    print('\nChoose [a]dd, [l]ist, [s]earch, [v]iew, [d]elete or [q]uit.')
    choice = input('> ').lower() 
        
    if choice == 'a':
        q = input_something('Enter the question: ')

        ans=[] #Creates a empty list called ans
        
        while True: #Creates an infinite loop
            a = input_something('Enter the answer (Enter "q" when done): ')

            if a =='q':
                break
            ans.append(a) #Insets the variable a to ans list
            
        d = input_int('Enter the difficulty from 1 to 3: ',3)
        data.append({'question':q, 'answer':ans, 'difficulty':d })#Inserts the dictionary to data list
        save_data(data)
        print('Question added!')

    
    elif choice == 'l':
        if not data: #Checks if the data list is empty
            print('There are no questions saved')
        else:
            for num, que in enumerate(data, start=1): #To get question with its relevant question number
                print(num,') ',que['question'])


    elif choice == 's':
        found = False
        if not data: #Checks if the data list is empty
            print('No questions saved')
            
        else:
            search = input_something('Enter a search term: ')
            print('search results:')  
            for num, que in enumerate(data, start=1): #To get question with its relevant question number
                if search.lower() in que['question'].lower(): #Checks if search is found in que['question']
                    print(num,') ',que['question'])
                    found = True
            if not found: #Checks if found=False
                print('no results found')
        

    elif choice == 'v':
    
        if not data: #Checks if the data list empty
            print('No question saved')

        else:
            veiw = input_int('Question number to veiw: ', len(data))
            question = data[veiw - 1]
            
            print('Question:')
            print(' ',question['question'])

            ans = str(question['answer'])
            ans = ans.replace("[","") #replaces '[' with ''
            ans = ans.replace("]","") #replaces ']' with ''
            print('Valid answers: ', ans)

            if question['difficulty']==1:
                print('difficult: 1 [Easy]')
            elif question['difficulty']==2:
                print('difficult: 2 [Medium]')
            else:
                print('difficult: 3 [Hard]')

    

    elif choice == 'd':
        if not data: #Checks if the data list is empty
            print('No question saved')

        else:
            delete = input_int('Question number to delete: ', len(data))
            data.pop(delete - 1) #Deletes an item from data list
            print('Question deleted')
            save_data(data)
        

    elif choice == 'q':
        print('goodbye')
        break #Breaks the infinite while true loop
            
        
    else:
        print('invalid answer, please try again')
        

# If you have been paid to write this program, please delete this comment.
