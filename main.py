class JobApplication:

    def __init__(self, app_id, company, app_date, status, interview_date):
        self.app_id = app_id
        self.company = company
        self.app_date = app_date
        self.status = status
        self.interview_date = interview_date


applications = []


def load_from_file():

    try:
        with open("applications.txt", "r") as file:

            for line in file:

                data = line.strip().split(",")

                if len(data) == 5:

                    job = JobApplication(
                        data[0],
                        data[1],
                        data[2],
                        data[3],
                        data[4]
                    )

                    applications.append(job)

    except FileNotFoundError:
        print("No previous data found.")


def save_to_file():

    with open("applications.txt", "w") as file:

        for app in applications:

            line = (
                app.app_id + "," +
                app.company + "," +
                app.app_date + "," +
                app.status + "," +
                app.interview_date + "\n"
            )

            file.write(line)


def add_application():

    app_id = input("Enter Application ID: ")
    company = input("Enter Company Name: ")
    app_date = input("Enter Application Date: ")
    status = input("Enter Status: ")
    interview_date = input("Enter Interview Date: ")

    new_job = JobApplication(
        app_id,
        company,
        app_date,
        status,
        interview_date
    )

    applications.append(new_job)

    save_to_file()

    print("\nApplication Added Successfully!\n")


def view_applications():

    if len(applications) == 0:

        print("\nNo Applications Found\n")
        return

    print("\n===== All Applications =====\n")

    for app in applications:

        print("ID:", app.app_id)
        print("Company:", app.company)
        print("Application Date:", app.app_date)
        print("Status:", app.status)
        print("Interview Date:", app.interview_date)
        print("----------------------------")


def search_application():

    company_name = input("Enter Company Name: ")

    found = False

    for app in applications:

        if app.company.lower() == company_name.lower():

            print("\nApplication Found\n")

            print("ID:", app.app_id)
            print("Company:", app.company)
            print("Application Date:", app.app_date)
            print("Status:", app.status)
            print("Interview Date:", app.interview_date)

            found = True

    if not found:
        print("Application Not Found")


def update_status():

    app_id = input("Enter Application ID: ")

    found = False

    for app in applications:

        if app.app_id == app_id:

            new_status = input("Enter New Status: ")

            app.status = new_status

            save_to_file()

            print("Status Updated Successfully")

            found = True

            break

    if not found:
        print("Application Not Found")


def delete_application():

    app_id = input("Enter Application ID: ")

    found = False

    for app in applications:

        if app.app_id == app_id:

            applications.remove(app)

            save_to_file()

            print("Application Deleted Successfully")

            found = True

            break

    if not found:
        print("Application Not Found")


# Load saved data when program starts
load_from_file()


while True:

    print("\n===== Job Application Tracker =====")
    print("1. Add Application")
    print("2. View Applications")
    print("3. Search Application")
    print("4. Update Status")
    print("5. Delete Application")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_application()

    elif choice == "2":
        view_applications()

    elif choice == "3":
        search_application()

    elif choice == "4":
        update_status()

    elif choice == "5":
        delete_application()

    elif choice == "6":

        print("Thank You For Using Job Application Tracker")
        break

    else:
        print("Invalid Choice")