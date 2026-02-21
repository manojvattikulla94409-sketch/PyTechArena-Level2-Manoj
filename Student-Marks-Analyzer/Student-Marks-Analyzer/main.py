import pandas as pd
import matplotlib.pyplot as plt
import os


def load_data():
    file_path = "marks.csv"

    if not os.path.exists(file_path):
        print("marks.csv file is missing in the project folder.")
        return None

    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print("Error while reading the file:", e)
        return None

    required_columns = ["Name", "Maths", "Physics", "Chemistry"]
    for column in required_columns:
        if column not in df.columns:
            print(f"Column '{column}' is missing in the dataset.")
            return None
    print("Data loaded successfully!\n")  
    return df


def calculate_results(df):
    df["Total"] = df[["Maths", "Physics", "Chemistry"]].sum(axis=1)
    df["Average"] = df["Total"] / 3
    return df


def show_averages(df):
    print("\nStudent Averages:")
    print(df[["Name", "Average"]].to_string(index=False))


def show_highest_lowest(df):
    highest = df.loc[df["Total"].idxmax()]
    lowest = df.loc[df["Total"].idxmin()]

    print("\nHighest Scorer:")
    print(f"{highest['Name']} with {highest['Total']} marks")

    print("\nLowest Scorer:")
    print(f"{lowest['Name']} with {lowest['Total']} marks")


def show_charts(df):

    # -------- Average Marks Bar Chart --------
    plt.figure(figsize=(10, 6))

    bars = plt.bar(df["Name"], df["Average"])

    plt.title("Average Marks per Student", fontsize=16, fontweight="bold")
    plt.xlabel("Students", fontsize=12)
    plt.ylabel("Average Marks", fontsize=12)

    plt.xticks(rotation=30)
    plt.grid(axis="y", linestyle="--", alpha=0.6)

    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2,
                 height,
                 f"{height:.1f}",
                 ha="center",
                 va="bottom")

    plt.tight_layout()
    plt.show()


    # -------- Total Marks Distribution --------
    plt.figure(figsize=(8, 5))

    plt.hist(df["Total"], bins=5)

    plt.title("Distribution of Total Marks", fontsize=16, fontweight="bold")
    plt.xlabel("Total Marks")
    plt.ylabel("Number of Students")

    plt.grid(axis="y", linestyle="--", alpha=0.6)

    plt.tight_layout()
    plt.show()


def main():
    df = load_data()

    if df is None:
        return

    df = calculate_results(df)

    while True:
        print("\n===== Student Marks Analyzer =====")
        print("1. View Student Averages")
        print("2. View Highest and Lowest Scorer")
        print("3. Generate Charts")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_averages(df)

        elif choice == "2":
            show_highest_lowest(df)

        elif choice == "3":
            show_charts(df)

        elif choice == "4":
            print("Exiting program.")
            break

        else:
            print("Invalid input. Please choose between 1 and 4.")


if __name__ == "__main__":
    main()