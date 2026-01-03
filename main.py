import random
import time
import sys

PIN_LENGTH = 4

def generate_password():
    max_value = 10**PIN_LENGTH - 1
    generated_password = random.randint(0, max_value)
    now_password = f"{generated_password:0{PIN_LENGTH}d}"
    
    return now_password

REAL_PASSWORD = generate_password()

def check_selected_password(guess_password: str) -> bool:
    return guess_password == REAL_PASSWORD

def password_selection():
    attempts = 0
    start = time.time()
    found = False

    for num in range(10**PIN_LENGTH):
        guess_password = f"{num:0{PIN_LENGTH}d}"
        attempts += 1

        sys.stdout.write(f"\rTrying: {guess_password}")
        sys.stdout.flush()    

        time.sleep(0.001)

        if check_selected_password(guess_password):
            found = True
            break

    duration = time.time() - start

    if found: 
        print(f"\nPASSWORD FOUND!!!!!!!!!: {guess_password} ")

    else: 
        print("PASSWORD NOT FOUND(((((")
    
    print(f"Attempts: {attempts}, Time: {duration}")

if __name__ == "__main__":
    password_selection()