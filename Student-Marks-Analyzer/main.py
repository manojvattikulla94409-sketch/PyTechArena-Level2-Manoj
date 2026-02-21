import pandas as pd
import matplotlib.pyplot as plt
import os


class StudentMarksAnalyzer:
    
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    # Loading data from CSV file
    def load_data(self):
        if not os.path.exists(self.file_path):
            print("marks.csv file is missing in the project folder.")
            return False

        try:
            self.df = pd.read_csv(self.file_path)
        except Exception as e:
            print("Error while reading the file:", e)
            return False

        required_columns = ["Name", "Maths", "Physics", "Chemistry"]
        for column in required_columns:
            if column not in self.df.columns:
                print(f"Column '{column}' is missing in the dataset.")
                return False

        if self.df.empty:
            print("Dataset is empty.")
            return False

        print("Data loaded successfully!\n")
        return True

    # Calculating Total and Average
    def calculate_results(self):
        self.df["Total"] = self.df[["Maths", "Physics", "Chemistry"]].sum(axis=1)
        self.df["Average"] = self.df["Total"] / 3

    def show_averages(self):
        print("\nStudent Averages:")
        print("{:<10} {:>8}".format("Name", "Average"))
        print("-" * 20)

        for _, row in self.df.iterrows():
            print("{:<10} {:>8.2f}".format(row["Name"], row["Average"]))

    def show_highest_lowest(self):
        highest = self.df.loc[self.df["Total"].idxmax()]
        lowest = self.df.loc[self.df["Total"].idxmin()]

        print("\nHighest Scorer:")
        print(f"{highest['Name']} with {highest['Total']} marks")

        print("\nLowest Scorer:")
        print(f"{lowest['Name']} with {lowest['Total']} marks")

    def show_charts(self):
        plt.figure(figsize=(12, 5))

        # Bar chart for average marks
        plt.subplot(1, 2, 1)
        plt.bar(self.df["Name"], self.df["Average"])
        plt.title("Average Marks per Student")
        plt.xlabel("Students")
        plt.ylabel("Average Marks")
        plt.xticks(rotation=30)

        # Histogram for total marks
        plt.subplot(1, 2, 2)
        plt.hist(self.df["Total"], bins=5, color="orange", edgecolor="green")
        plt.title("Total Marks Distribution")
        plt.xlabel("Total Marks")
        plt.ylabel("Number of Students")

        plt.tight_layout()
        plt.show()

def main():
    analyzer = StudentMarksAnalyzer("marks.csv")

    if not analyzer.load_data():
        return

    analyzer.calculate_results()

    while True:
        print("\n===== Student Marks Analyzer =====")
        print("1. View Student Averages")
        print("2. View Highest and Lowest Scorer")
        print("3. Generate Charts")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            analyzer.show_averages()

        elif choice == "2":
            analyzer.show_highest_lowest()

        elif choice == "3":
            analyzer.show_charts()

        elif choice == "4":
            print("Exiting program.")
            break

        else:
            print("Invalid input. Please choose between 1 and 4.")


if __name__ == "__main__":
    main()
