
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


class TitanicAnalyzer:

    def __init__(self):
        self.data = None

    def load_dataset(self):
        try:
            path = input("Enter Dataset Path (e.g. data/sales_data.csv): ").strip()
            self.data = pd.read_csv(path)
            print("Data loaded successfully!")
            return self.data

        except:
            print('File not Found!!')
            print()

    def explore_dataset(self):
        
        
        print("---------- EXPLORE DATASET ----------")
        print("1. Display First 5 Rows")
        print("2. Display Last 5 Rows")
        print("3. Display Column Names")
        print("4. Display Data Types")
        print("5. Display Statistical Summary")

        try:
            choice = input("Enter Your Choice: ")

            if choice == '1':
                print(self.data.head())

            elif choice == '2':
                print(self.data.tail())

            elif choice == '3':
                print(self.data.columns)

            elif choice == '4':
                print(self.data.dtypes)

            elif choice == '5':
                print(self.data.describe())

            else:
                print("Enter valid Choice!")

        except:
            print("First Load Dataset")

    def clean_dataset(self):

        print("="*10, "CLEAN DATASET", "="*10)
        print("1. Display Rows with Missing Values")
        print("2. Fill Missing Values with Mean")
        print("3. Drop Rows with Missing Values")
        print("4. Fill Missing Values With First")

        try:
            choice = input("Enter Your choice:- ")

            if choice == '1':
                print(self.data.isnull().sum())

            elif choice == '2':
                print(self.data.fillna().mean(numeric_only=True))
                print(self.data.isnull().sum())

            elif choice == '3':
                print(self.data.dropna(inplace=True))
                print(self.data.isnull().sum())

            elif choice == '4':
                print(self.data.ffill())

            else:
                print("Invalid Choice!")

        except:
            print("First Load Dataset")

    def advanced_analysis(self):

        print("="*10, "TITANIC ADVANCED ANALYSIS", "="*10)
        print("1. Calculate Survival Rate by Age Group")
        print("2. Find Highest and Lowest Survival Rate by Passenger Class")
        print("3. Analyze Survival Rate by Gender and Passenger Class")
        print("4. Find Most Expensive Fare and Its Survival Rate")
        print("5. Find Top 5 Passenger Classes with Highest Survival Rate")
        print("6. Create Final Titanic Report")

        try:
            choice = input("Enter Your Choice: ")

            if choice == '1':
                print(self.data.groupby('Survived')['Age'].mean().round(2))

            elif choice == '2':
                print("Minimum", self.data.groupby('Survived')['Pclass'].min())
                print("Maximum", self.data.groupby('Survived')['Pclass'].max())

            elif choice == '3':
                print(self.data.groupby('Gender')[['Survived', 'Pclass']].sum())

            elif choice == '4':
                print("Most Expensive Fare:", self.data["Fare"].max())

            elif choice == '5':
                print((self.data.groupby('Pclass')['Survived'].mean() * 100).round(2).sort_values(ascending=False).head(5))

            elif choice == '6':
                print("========== FINAL TITANIC REPORT ==========")
                print("Total Passengers:", len(self.data))
                print("Total Survived:", self.data['Survived'].sum())
                print("Total Not Survived:", len(self.data) - self.data['Survived'].sum())
                print("Overall Survival Rate:", (self.data['Survived'].mean() * 100).round(2))
                print(self.data[['Survived', 'Pclass', 'Age', 'Fare']].describe())

            else:
                print("Invalid choice")

        except:
            print("First Load Dataset")

    def visualization(self):

        print("="*10, "TITANIC DATA VISUALIZATION", "="*10)
        print("1. Passenger Class vs Average Age Line Chart")
        print("2. Survival Rate by Gender Bar Chart")
        print("3. Age vs Fare Scatter Plot")
        print("4. Survival Rate by Passenger Class Pie Chart")
        print("5. Age Distribution Histogram")
        print("6. Correlation Heatmap")

        try:
            choice = input("Enter Your Choice: ")

            if choice == '1':
                data1 = self.data.groupby('Pclass')['Age'].mean().reset_index()

                sns.lineplot(
                    data=data1,
                    x='Pclass',
                    y='Age',
                    marker='*'
                )

                plt.title('Passenger Class vs Average Age Chart')
                plt.xticks(rotation=45)
                plt.xlabel('Passenger Class')
                plt.ylabel('Age')
                plt.legend()
                plt.tight_layout()
                plt.show()

            elif choice == '2':
                data2 = self.data.groupby('Gender')['Survived'].mean().reset_index()

                sns.barplot(
                    data=data2,
                    x='Gender',
                    y='Survived',
                    hue='Gender'
                )

                plt.title('Survival Rate by Gender Bar Chart')
                plt.xticks(rotation=45)
                plt.xlabel('Passenger Class')
                plt.ylabel('Age')
                plt.legend()
                plt.tight_layout()
                plt.show()

            elif choice == '3':
                sns.scatterplot(x='Age', y='Fare', data=self.data, hue='Survived')
                plt.title("Age vs Fare Scatter Plot")
                plt.xlabel("Age")
                plt.ylabel("Fare")
                plt.legend(title="Survived")
                plt.show()

            elif choice == '4':
                survival_rate = self.data.groupby('Pclass')['Survived'].mean() * 100

                plt.figure(figsize=(6, 6))
                plt.pie(survival_rate, labels=survival_rate.index, autopct='%1.2f%%')
                plt.legend()
                plt.title("Survival Rate by Passenger Class")
                plt.show()

            elif choice == '5':
                sns.histplot(self.data['Age'], bins=20, kde=True)
                plt.title("Age Distribution Histogram")
                plt.xlabel("Age")
                plt.ylabel("Count")
                plt.show()

            elif choice == '6':
                numeric_data = self.data[['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare']]
                sns.heatmap(numeric_data.corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1, center=0)
                plt.title("Correlation Heatmap")
                plt.show()

            else:
                print("Enter valid choice")

        except:
            print("First Load Dataset")

    def titanic_analysis(self):
        
        print("---------- TITANIC DATA ANALYSIS ----------")
        print("1. Calculate Average Age by Survival")
        print("2. Find Minimum and Maximum Passenger Class by Survival")
        print("3. Analyze Survival and Passenger Class by Sex")
        print("4. Find Most Expensive Fare and Its Survival Rate")
        print("5. Analyze Family Size and Survival")
        print("6. Find Top 5 Passenger Classes with Highest Survival Rate")
        print("7. Analyze Missing Age Data and Survival")
        print("8. Create Final Titanic Report")

        try:
            choice = input("Enter Your choice: ")

            if choice == '1':
                print(self.data.groupby('Survived')['Age'].mean().round(2))

            elif choice == '2':
                print("Minimum:", self.data.groupby('Survived')['Pclass'].min())
                print("Maximum:", self.data.groupby('Survived')['Pclass'].max())

            elif choice == '3':
                print(self.data.groupby('Gender')[['Survived', 'Pclass']].mean())

            elif choice == '4':
                print("Most Expensive Fare:", self.data['Fare'].max())
                highest_fare = self.data['Fare'].max()
                highest_fare_data = self.data[self.data['Fare'] == highest_fare]
                print("Survival Rate for Most Expensive Fare:", (highest_fare_data['Survived'].mean() * 100).round(2))

            elif choice == '5':
                self.data['Family Size'] = self.data['SibSp'] + self.data['Parch'] + 1
                print(self.data.groupby('Family Size')['Survived'].mean() * 100)

            elif choice == '6':
                print((self.data.groupby('Pclass')['Survived'].mean() * 100).round(2).sort_values(ascending=False).head(5))

            elif choice == '7':
                missing_age = self.data[self.data['Age'].isnull()]
                print("Total Missing Age Records:", len(missing_age))
                print("Survival Rate for Missing Age Data:", (missing_age['Survived'].mean() * 100).round(2))

            elif choice == '8':
                print("---------- FINAL TITANIC REPORT ----------")
                print("Total Passengers:", len(self.data))
                print("Total Survived:", self.data['Survived'].sum())
                print("Total Not Survived:", len(self.data) - self.data['Survived'].sum())
                print("Overall Survival Rate:", (self.data['Survived'].mean() * 100).round(2))
                print(self.data[['Survived', 'Pclass', 'Age', 'Fare']].describe())

            else:
                print("Invalid choice!!")

        except:
            print("First Load Dataset")



def main():
    obj = TitanicAnalyzer()

    print("="*5, "TITANIC SURVIVAL DATA ANALYSIS", "="*5)

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Load Dataset")
        print("2. Explore Dataset")
        print("3. Clean Dataset")
        print("4. Advanced Analysis")
        print("5. Data Visualization")
        print("6. Titanic Data Analysis")
        print("7. Exit")

        choice = input("Enter Your Choice: ")

        if choice == '1':
            obj.load_dataset()

        elif choice == '2':
            obj.explore_dataset()

        elif choice == '3':
            obj.clean_dataset()

        elif choice == '4':
            obj.advanced_analysis()

        elif choice == '5':
            obj.visualization()

        elif choice == '6':
            obj.titanic_analysis()

        elif choice == '7':
            print("Thank You for Using Titanic Data Analysis!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()
