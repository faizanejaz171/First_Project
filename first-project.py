import random as r

subjects = ["Nawaz Sharif", "Imran Khan", "Asif Ali Zardari", "Bilawal Bhutto", "Shehbaz Sharif", "Maryam Nawaz"]

verbs = ["is visiting", "is addressing", "is criticizing", "is supporting", "is opposing", "is leading"]

objects = ["Rickshaw", "Truck", "Car", "Bus", "Motorcycle", "Bicycle"]

while True:
    subject = r.choice(subjects)
    verb = r.choice(verbs)
    object = r.choice(objects)
     
    all_together = f"{subject} {verb} a {object}."
    print(all_together)         
    
    user_input = input("Do you want to generate another sentence? (yes/no): ")
    if user_input.lower() == 'no':
        break

print("Thank you for using the sentence generator!")
print("Goodbye!")
