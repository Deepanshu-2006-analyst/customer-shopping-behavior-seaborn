# SEABORN PROJECT 2

# SHOPPING TRENDS





# PHASE 1. DATA EXPLORATION


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


df = pd.read_csv("shopping_trends.csv")







# printing top and bottom rows

print("top rows are")
print(df.head())
print('\nbottom rows are')
print(df.tail())


# printing data types and names of columns
print('\ncolumn names')
print(df.columns)

print('\ncolumns datatype')
print(df.dtypes)



# printing total number of rows and column names

print('total number of rows:',len(df))
print('total number of columns: ',len(df.columns))




# missing values analyses

print(df.isnull().sum())
print(df.duplicated().sum())








# PHASE 2. DATA VISUALIZATION



# customer age distribution


sns.histplot(x = 'Age',data=df ,kde=True,color='green')
plt.title("Age distribution")
plt.xlabel('Age')
plt.ylabel('Count')
plt.tight_layout()
plt.show()





# PURCHASE AMOUNT DISTRIBUTION

sns.histplot(x = 'Purchase Amount (USD)',data=df , kde=True)
plt.title('Purchase amount distribution')
plt.xlabel('Purchase amount')
plt.ylabel('Count')
plt.tight_layout()
plt.show()






# CUSTOMER COUNT BY GENDER

# count plot

sns.countplot(x = 'Gender',data=df )
plt.xlabel('Gender')
plt.title('Customer count')
plt.tight_layout()
plt.show()






# PURCHASES COUNT BY CATEGORY

sns.countplot(x = 'Category',data=df,color = 'green')
plt.xlabel('Category')
plt.title("Purchases count by category")
plt.tight_layout()
plt.show()





# PURCHASE AMOUNT BY GENDER

# BOXPLOT

sns.boxplot(x = 'Gender',y = 'Purchase Amount (USD)',data=df ,hue='Subscription Status',palette='spring')
plt.title('Purchase amount by gender')
plt.xlabel('Gender')
plt.ylabel('Amount')
plt.tight_layout()
plt.show()








# PURCHASES BY SEASON

# COUNTPLOT

sns.countplot(x = 'Season',data=df , hue='Category',palette='GnBu')
plt.xlabel('Season')
plt.title('Purchases by season')
plt.tight_layout()
plt.show()






# REVIEW RATING BY CATEGORY

# BOXPLOT

sns.boxplot(x = 'Category',y = 'Review Rating' , data=df , hue='Gender',palette='viridis')
plt.title('Review rating by category')
plt.xlabel('Category')
plt.ylabel('Review rating')
plt.tight_layout()
plt.show()






# PURCHASE AMOUNT BY CATEGORY

# VIOLIN PLOT

sns.violinplot(x = 'Category',y = 'Purchase Amount (USD)',data=df,hue = 'Gender',palette='spring')
plt.title('Purchase amount by category')
plt.xlabel('Category')
plt.ylabel('Amount')
plt.tight_layout()
plt.show()





# PURCHASE BY PAYMENT METHOD

sns.countplot(x = 'Payment Method',data=df , hue='Gender',palette='viridis')
plt.title('Payment methods')
plt.xlabel('Methods')
plt.tight_layout()
plt.show()






# PREVIOUS PURCHASE VS REVIEW RATING

# SCATTERPLOT

sns.scatterplot(x = 'Previous Purchases',y='Review Rating' , data=df , hue = 'Gender',palette='spring')
plt.title('Previous purchases vs Review rating')
plt.xlabel('Purchase')
plt.ylabel('Review rating')
plt.tight_layout()
plt.show()






# CUSTOMER AGE BY GENDER

# KDE PLOT

sns.kdeplot(x = 'Age',data=df , hue='Gender',palette='viridis',fill=False)
plt.title("customer age by gender")
plt.xlabel('Age')
plt.tight_layout()
plt.show()





# SHOPPING FREQUENCY BY CATEGORY

sns.boxplot(x = 'Category' , y = 'Frequency of Purchases' , data=df , hue = 'Gender' , palette= 'viridis')
plt.title("Shopping frequency by category")
plt.xlabel('Category')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()




# PURCHASE AMOUNT BY DISCOUNT STATUS

sns.violinplot(x = 'Discount Applied' , y = 'Purchase Amount (USD)' , data=df , hue = 'Gender' , palette='Set2')
plt.title('Purchase amount by discount status')
plt.xlabel('Discount applied')
plt.ylabel('Purchase amount')
plt.tight_layout()
plt.show()





# CUSTOMER COUNT BY SHIPPING TYPE

sns.countplot(y = 'Shipping Type' , data=df , hue = 'Gender' , palette='muted')
plt.ylabel('Shipping type')
plt.title("Customer count by shipping type")
plt.tight_layout()
plt.show()






# REVIEW RATING BY SUBSCRIPTION STATUS

sns.boxplot(x = 'Subscription Status' , y = 'Review Rating' , data=df , hue='Gender' , palette= 'coolwarm')
plt.title("Review rating by subscription status")
plt.xlabel('Subscription status')
plt.ylabel('Review rating')
plt.tight_layout()
plt.show()





# CUSTOMER COUNT BY AGE GROUP

sns.histplot(x = 'Age',bins = 8 , data=df ,hue = 'Gender' , palette='viridis')
plt.xlabel('Age')
plt.title('Customer count by age group')
plt.tight_layout()
plt.show()






# PURCHASE AMOUNT BY SEASON

sns.boxplot(x = 'Season' , y = 'Purchase Amount (USD)' , data=df , hue = 'Gender' , palette= 'Set3')
plt.xlabel('Season')
plt.ylabel('Amount')
plt.title('Purchase amount by season')
plt.tight_layout()
plt.show()








# DISCOUNT USAGE BY PRODUCT CATEGORY

sns.countplot(x = 'Category' , data=df , hue = 'Discount Applied' , palette='viridis')
plt.xlabel('Category')
plt.title('Discount usage by product category')
plt.tight_layout()
plt.show()








# PURCHASE AMOUNT VS PREVIOUS PURCHASE

sns.scatterplot(y = 'Purchase Amount (USD)' , x= 'Previous Purchases' , data=df , hue = 'Gender' , palette='spring')
plt.ylabel('Purchase amount')
plt.xlabel('Previous purchase amount')
plt.title("Purchase amount vs Previous amount")
plt.tight_layout()
plt.show()