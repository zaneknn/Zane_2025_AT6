class UserInputValidator:
    def __init__(self):
        pass

    def validate_positive_integers(self, string_list):
        results = []
        for s in string_list:
            if s.isdigit() and int(s) > 0:
                results.append((s, True))
            else:
                results.append((s, False))
        return results
    
    def display_validation_message(self, string_list):
        results = self.validate_positive_integers(string_list)
        for value, valid in results:
            if valid:
                print(f"The '{value}' is a valid positive integer.")
            else:
                print(f"The '{value}' is not a valid positive integer.")