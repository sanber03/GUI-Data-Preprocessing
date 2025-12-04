from PySide6.QtCore import Qt,QAbstractTableModel
from ui_design_1 import Ui_MainWindow
from PySide6.QtWidgets import QApplication,QMainWindow,QPushButton, QWidget,QFileDialog,QTableView,QTextEdit,QTableWidgetItem,QHeaderView,QSpinBox,QVBoxLayout
import pandas as pd
import os
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from Utils import skewness, kurtosis_test, perform_normaltest, perform_kstest, pearson, spearman,  perform_anova_test
from Utils import handle_missing_values , remove_outliers
from Utils import numerical_transformation,categorical_transformation,feature_selection
from scipy.stats import f_oneway

class MySideBar(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Data Preprocessing")
        self.pushButton.clicked.connect(self.OpenFile)
        self.pushButton_2.clicked.connect(self.dataHead)
        self.pushButton_3.clicked.connect(self.execute_test)
        
        self.Add_Data_1.clicked.connect(self.switch_to_Add_Data)
        self.Add_Data_2.clicked.connect(self.switch_to_Add_Data)

        self.Data_Understanding_1.clicked.connect(self.switch_to_Data_Understanding)
        self.Data_Understanding_2.clicked.connect(self.switch_to_Data_Understanding)

        self.EDA_1.clicked.connect(self.switch_to_EDA)
        self.EDA_2.clicked.connect(self.switch_to_EDA)

        self.Data_Cleaning_1.clicked.connect(self.switch_to_Data_Cleaning)
        self.Data_Cleaning_2.clicked.connect(self.switch_to_Data_Cleaning)

        self.Data_Transformation_1.clicked.connect(self.switch_to_Data_Transformation)
        self.Data_Transformation_2.clicked.connect(self.switch_to_Data_Transformation)

        self.Icon_Name_Widget.setHidden(True)

        self.spinBox.valueChanged.connect(self.update_table)
   
        self.comboBox.currentIndexChanged.connect(self.handle_combobox)
         # Initially hide both widgets
        self.labelSummary.setVisible(False)
        self.tableWidgetStats.setVisible(False)
        self.textEdit.setVisible(False)
         # Add for the EDA page
        self.comboBox_2.currentIndexChanged.connect(self.handle_combobox2)
        self.comboBox_5.currentIndexChanged.connect(self.handle_combobox2)
        self.comboBox_6.setVisible(False) 
        self.comboBox_6.currentIndexChanged.connect(self.handle_combobox2)
         # Add for the Data Cleaning page
        self.comboBox_missing_values.currentIndexChanged.connect(self.handle_missing_values)
        self.comboBox_outliers.currentIndexChanged.connect(self.handle_outliers)
        
        self.pushButton_4.clicked.connect(self.update_table_after_cleaning_or_transformation)
        self.Save.clicked.connect(self.save_data)
        # Add for the Data transformation page
        self.comboBox_4.currentIndexChanged.connect(self.handle_numerical_transformation)
        self.comboBox_7.currentIndexChanged.connect(self.handle_categorical_transformation)
        self.pushButton_5.clicked.connect(self.update_table_after_cleaning_or_transformation)
    




    def OpenFile(self):
        try:
            options = QFileDialog.Options()
            options |= QFileDialog.DontUseNativeDialog
            path, _ = QFileDialog.getOpenFileName(self, 'Open File', os.getenv('HOME'), 'CSV (*.csv);;Excel (*.xlsx *.xls)', options=options)
            if path:
                if path.endswith('.csv'):
                    self.all_data = pd.read_csv(path)
                elif path.endswith('.xlsx') or path.endswith('.xls'):
                    self.all_data = pd.read_excel(path)
                else:
                    print("Unsupported file format")
                self.populate_column_combobox()
        except Exception as e:
            print(f"Failed to open file: {e}")

    def dataHead(self):
        numColomn = self.spinBox.value()
        if numColomn == 0:
            NumRows = len(self.all_data.index)
        else:
            NumRows = numColomn
        self.tableWidget.setColumnCount(len(self.all_data.columns))
        self.tableWidget.setRowCount(NumRows)
        self.tableWidget.setHorizontalHeaderLabels(self.all_data.columns)

        for i in range(NumRows):
            for j in range(len(self.all_data.columns)):
                self.tableWidget.setItem(i, j, QTableWidgetItem(str(self.all_data.iat[i, j])))

        self.tableWidget.resizeColumnsToContents()
        self.tableWidget.resizeRowsToContents()
   
    def update_table(self, value):
        numRows = min(value, len(self.all_data.index))
        self.tableWidget.setRowCount(numRows)

        for i in range(numRows):
            for j in range(len(self.all_data.columns)):
                self.tableWidget.setItem(i, j, QTableWidgetItem(str(self.all_data.iat[i, j])))

        self.tableWidget.resizeColumnsToContents()
        self.tableWidget.resizeRowsToContents()

    def populate_column_combobox(self):
        self.comboBox_5.clear()
        self.comboBox_6.clear()
        if self.all_data is not None:
            columns = self.all_data.columns.tolist()
            print(f"Columns: {columns}")  # Debug print to check columns
            self.comboBox_5.addItems(columns)
            self.comboBox_6.addItems(columns)
            

    def handle_combobox(self, index):
        if index == 0 or index == 1:
            self.labelSummary.setVisible(True)
            self.tableWidgetStats.setVisible(False)
            if index == 0:
                self.show_shape()
            elif index == 1:
                self.show_data_types()
        elif index == 2 or index == 3:
            self.labelSummary.setVisible(False)
            self.tableWidgetStats.setVisible(True)
            if index == 2:
                self.show_describe()
            elif index == 3:
                self.show_null_values()

    def handle_combobox2(self):
        selected_option = self.comboBox_2.currentText()
        selected_column = self.comboBox_5.currentText()
        selected_column2 = self.comboBox_6.currentText()

        # Determine which comboboxes to show based on the selected test
        if selected_option in ["Skewness Test", "Kurtosis Test", "Normality Test", "Kolmogorov Smirnov Test"]:
            self.comboBox_6.setVisible(False)  # Hide the second combobox
          
        elif selected_option in ["Pearson Correlation", "Spearmann Correlation","Anova Test"]:
            self.comboBox_6.setVisible(True)  # Show the second combobox
        else:
            self.comboBox_6.setVisible(False)  # Hide the second combobox for other options

    def handle_missing_values(self):
        selected_option = self.comboBox_missing_values.currentText()
        if selected_option:
            self.all_data = handle_missing_values(self.all_data, selected_option)
            
    def handle_outliers(self):
        selected_option = self.comboBox_outliers.currentText()
        if selected_option:
            self.all_data = remove_outliers(self.all_data, selected_option)
            
    def handle_numerical_transformation(self):
        selected_option=self.comboBox_4.currentText()
        if selected_option:
           self.all_data=numerical_transformation(self.all_data,selected_option)

    def handle_categorical_transformation(self):
        selected_option=self.comboBox_7.currentText()
        if selected_option:
            self.all_data=categorical_transformation(self.all_data,selected_option)

    def update_table_after_cleaning_or_transformation(self):
        # Refresh the data table to show the updated data
        self.dataHead()  # Update the table to show changes

    def save_data(self):

        if self.all_data is not None:
            options = QFileDialog.Options()
            options |= QFileDialog.DontUseNativeDialog
            path, _ = QFileDialog.getSaveFileName(self, 'Save File', os.getenv('HOME'), 'CSV (*.csv);;Excel (*.xlsx *.xls)', options=options)
            if path:
                try:
                    if path.endswith('.csv'):
                        self.all_data.to_csv(path, index=False)
                    elif path.endswith('.xlsx') or path.endswith('.xls'):
                        self.all_data.to_excel(path, index=False)
                    else:
                        print("Unsupported file format")
                    
                except Exception as e:
                    print(f"Failed to save file: {e}")
    

    def show_test_result(self, test_function, column):
        if self.all_data is not None and column in self.all_data.columns:
            data = self.all_data[column]
            result = test_function(data)
            self.textEdit.setVisible(True)  # Show the QTextEdit widget
            self.textEdit.setText(result)

    def show_test_result_2cols(self, test_function, column1, column2):
        if self.all_data is not None and column1 in self.all_data.columns and column2 in self.all_data.columns:
            data1 = self.all_data[column1]
            data2 = self.all_data[column2]
            result = test_function(data1, data2)
            self.textEdit.setVisible(True)  # Show the QTextEdit widget
            self.textEdit.setText(result)

    def show_shape(self):
        if self.all_data is not None:
            shape = self.all_data.shape
            self.labelSummary.setText(f"Shape of Data: {shape}")

    def show_data_types(self):
        if self.all_data is not None:
            data_types = self.all_data.dtypes
            self.labelSummary.setText(f"Data Types:\n{data_types}")

    def show_describe(self):
        if self.all_data is not None:
            describe = self.all_data.describe()
            self.populate_table(describe, row_headers=True)

    def show_null_values(self):
        if self.all_data is not None:
            null_values = self.all_data.isnull().sum().to_frame(name='Null Values')
            null_values.index.name = 'Column'
            self.populate_table(null_values, row_headers=True)

    def populate_table(self, data, row_headers=False):


        self.tableWidgetStats.setColumnCount(len(data.columns))
        self.tableWidgetStats.setRowCount(len(data.index))
        self.tableWidgetStats.setHorizontalHeaderLabels(data.columns.astype(str))

        if row_headers:
            self.tableWidgetStats.setVerticalHeaderLabels(data.index.astype(str))

        for i in range(len(data.index)):
            for j in range(len(data.columns)):
                self.tableWidgetStats.setItem(i, j, QTableWidgetItem(str(data.iat[i, j])))

        self.tableWidgetStats.resizeColumnsToContents()
        self.tableWidgetStats.resizeRowsToContents()

    def execute_test(self):
        selected_option = self.comboBox_2.currentText()
        selected_column = self.comboBox_5.currentText()
        selected_column2 = self.comboBox_6.currentText() if self.comboBox_6.isVisible() else None
        if selected_option == "Skewness Test":
            self.show_test_result(skewness, selected_column)
        elif selected_option == "Kurtosis Test":
            self.show_test_result(kurtosis_test, selected_column)
        elif selected_option == "Normality Test":
            self.show_test_result(perform_normaltest, selected_column)
        elif selected_option == "Kolmogorov Smirnov Test":
            self.show_test_result(perform_kstest, selected_column)
        elif selected_option == "Pearson Correlation":
            self.show_test_result_2cols(pearson, selected_column, selected_column2)
        elif selected_option == "Spearmann Correlation":
            self.show_test_result_2cols(spearman, selected_column, selected_column2)
        elif selected_option == "Anova Test":
            self.show_anova_test(selected_column, selected_column2)
        else:
            print("No test selected or test not implemented.")


    def show_anova_test(self, column1, column2):      
     if self.all_data is not None and column1 in self.all_data.columns and column2 in self.all_data.columns:
        result = perform_anova_test(self.all_data, column1, column2)
        self.textEdit.setVisible(True)  # Show the QTextEdit widget
        self.textEdit.setText(result)


    def switch_to_Add_Data(self):
        self.stackedWidget.setCurrentIndex(0)
    
    def switch_to_Data_Understanding(self):
        self.stackedWidget.setCurrentIndex(1)
    
    def switch_to_EDA(self):
        self.stackedWidget.setCurrentIndex(2)
    
    def switch_to_Data_Cleaning(self):
        self.stackedWidget.setCurrentIndex(3)
    
    def switch_to_Data_Transformation(self):
        self.stackedWidget.setCurrentIndex(4)