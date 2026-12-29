#1. rstrip() =======> To remove spaces at right hand side
#2. lstrip() =======> To remove spaces at left hand side
#3. strip() =======> To remove spaces at both sides

programming=input("Enter your programming name: ")
p_name=programming.strip()
if p_name == 'python':
    print(p_name)
elif p_name == 'java':
    print(p_name)
elif p_name == 'c++':
    print(p_name)
else:
    print("wrong programming name")