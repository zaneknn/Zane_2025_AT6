from user_input_validator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()

example1 = ["2","zane","58"]
example2 = ["66","-56","apple"]

print("Example 1: ")
validator1.display_validation_message(example1)
print("Example 2: ")
validator2.display_validation_message(example2)