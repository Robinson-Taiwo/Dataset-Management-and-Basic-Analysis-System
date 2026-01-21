# Dataset Management and Basic Analysis System

class DataSet:
    def __init__(self, data_file, category_file):
        self.data_file = data_file
        self.category_file = category_file
        self.data = []
        self.categories = set()

    # Load numerical data

    def load_data(self):
        try:
            file = open(self.data_file, "r")
        except FileNotFoundError:
            print("Error: File does not exist")
            return False

        lines = file.readlines()
        file.close()

        if len(lines) == 0:
            print("Error: File is empty")
            return False

        for line in lines:
            try:
                number = float(line.strip())
                self.data.append(number)
            except ValueError:
                print("Error: File contains non-numeric values")
                return False

        return True

    # Calculate total

    def get_total(self):
        total = 0
        for value in self.data:
            total += value
        return total

    # Calculate average

    def get_average(self):
        total = 0
        count = 0
        for value in self.data:
            total += value
            count += 1
        return total / count

    # Calculate minimum

    def get_minimum(self):
        minimum = self.data[0]
        for value in self.data:
            if value < minimum:
                minimum = value
        return minimum

    # Calculate maximum

    def get_maximum(self):
        maximum = self.data[0]
        for value in self.data:
            if value > maximum:
                maximum = value
        return maximum

    # Load categories using set

    def load_categories(self):
        try:
            file = open(self.category_file, "r")
        except FileNotFoundError:
            print("Error: Category file not found")
            return

        for line in file:
            item = line.strip()
            if item != "":
                self.categories.add(item)

        file.close()

    # Display results

    def display_results(self):
        total = self.get_total()
        average = self.get_average()
        minimum = self.get_minimum()
        maximum = self.get_maximum()

        print("\n--- Analysis Result ---")
        print("Total:", total)
        print("Average:", average)
        print("Minimum:", minimum)
        print("Maximum:", maximum)

        if average > 50:
            print("Performance: High Performance")
        else:
            print("Performance: Needs Improvement")

        print("Number of unique categories:", len(self.categories))

        return total, average, minimum, maximum

    # Save report to file

    def save_report(self, total, average, minimum, maximum):
        file = open("report.txt", "w")
        file.write("DATA ANALYSIS REPORT\n")
        file.write("Total: " + str(total) + "\n")
        file.write("Average: " + str(average) + "\n")
        file.write("Minimum: " + str(minimum) + "\n")
        file.write("Maximum: " + str(maximum) + "\n")
        file.write("Unique Categories: " + str(len(self.categories)) + "\n")

        if average > 50:
            file.write("Performance: High Performance\n")
        else:
            file.write("Performance: Needs Improvement\n")

        file.close()
        print("\nReport saved successfully as report.txt")


# Program execution

dataset = DataSet("numbers.txt", "categories.txt")

if dataset.load_data():
    dataset.load_categories()
    results = dataset.display_results()
    dataset.save_report(*results)
else:
    print("Program stopped due to file error.")
