def check(datapoint):
    """
    Checks that a specific datapoint is the correct data type

    Args:
        datapoint (str): datapoint to check

    Returns:
        bool:
    """
    try: 
        float(datapoint)
        return True
    except ValueError:
        print("Please enter number.")
        return False


def get_datapoints(mailing_data):
    """
    Gets all forms of mailing data

    Args:
        mailing_data (list): length, height, thickness, start, end

    Returns:
        float: length
        float: height
        float: thickness
        int: start
        int: end
    """
    for i in range(3):
        mailing_data[i] = float(mailing_data[i])
    for i in range(2):
        mailing_data[i+3] = int(mailing_data[i+3])
    
    return mailing_data


def get_size(mailing_data):
    """
    Gets  user input of size and checks if in correct format

    Args:
        variable(str): variable trying to get from user
    
    Returns:
        user_variable(str): user inputted variable
    """


def get_zone(mailing_data):
    """
    gets user starts and end zip code and checks if in correct format
    """


def main():
    while True:
        issues = False
        mailing_data = input("Enter data: ").split()

        if len(mailing_data) != 5:
            print("Please enter all information")
            continue

        for data in mailing_data:
            if not check(data):
                issues = True
                break

        if not issues:
            mailing_data = get_datapoints(mailing_data)
            break

    print(mailing_data)


main()