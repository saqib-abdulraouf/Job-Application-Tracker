# Job Application Tracker

## Description
A Python project that helps users track job applications.

## Features
- Add Application
- View Applications
- Search Application
- Update Status
- Delete Application
- Save Data to File

## Technologies Used
- Python
- OOP
- File Handling

## Requirements

- Use Python 3.14.0

## How to Run
1. Open terminal

2. Navigate to the project folder

3. Run:
   python main.py

4. Use the menu options displayed on the screen

## Menu Options

### 1. Add Application

Select option **1** to add a new job application.

The program will ask for:

* Application ID
* Company Name
* Application Date
* Status
* Interview Date


### 2. View Applications

Select option **2** to view all saved job applications.

The program will display:

* Application ID
* Company Name
* Application Date
* Status
* Interview Date

### 3. Search Application

Select option **3** to search for a specific application.

Enter the company name. If a matching application is found, its details will be displayed on the screen.

### 4. Update Status

Select option **4** to update the status of an existing application.

The user must enter:

* Application ID
* New Status

The application status will be updated and saved to the file.

Example statuses:

* Applied
* Pending
* Interview Scheduled
* Rejected
* Accepted

### 5. Delete Application

Select option **5** to delete an application.

The user must enter the Application ID of the record that needs to be removed.

### 6. Exit

Select option **6** to close the program.

All application records remain saved in the `applications.txt` file and will be loaded automatically when the program is started again.


