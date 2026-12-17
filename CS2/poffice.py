"""
┌───────────────────────────────────────────────────────────────────────────┐
│                                Postoffice                                 |
├───────────────────────────────────────────────────────────────────────────┤
│ Name: Wyatt Zabel                                                         │
| Course: CS2                                                               |
│ Log: Finished project (1.0)                                               |
| Bugs: N/K                                                                 │
│ Description:  Takes in dimensiosn and zip codes for mailing 5 times       |
| Gives price of package that user wants to send or says is unmailable.     |
└───────────────────────────────────────────────────────────────────────────┘
"""

def get_data(mailing_data):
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
    length = float(mailing_data[0])
    height = float(mailing_data[1])
    thickness = float(mailing_data[2])
    start_zip = int(mailing_data[3])
    end_zip = int(mailing_data[4])

    return length, height, thickness, start_zip, end_zip


def get_size(length, height, thickness):
    """
    Determines the mail class.

    Args:
        length (float): Length in inches.
        height (float): Height in inches.
        thickness (float): Thickness in inches.

    Returns:
        str: The mail class, or "unmailable".
    """
    if 3.5 <= length <= 4.25 and 3.5 <= height <= 6 and 0.007 <= thickness <= 0.016:
        return "regular post card"

    elif 4.25 < length < 6 and 6 < height < 11.5 and 0.007 <= thickness <= 0.015:
        return "large post card"

    elif 3.5 <= length <= 6.125 and 5 <= height <= 11.5 and 0.016 < thickness < 0.25:
        return "envelope"

    elif 6.125 < length < 24 and 11 <= height <= 18 and 0.25 <= thickness <= 0.5:
        return "large envelope"

    elif length >= 24 or height > 18 or thickness > 0.5:
        total_size = length + 2 * height + 2 * thickness
        if total_size <= 84:
            return "package"
        elif total_size <= 130:
            return "large package"

    return "unmailable"


def get_zone(zipcode):
    """
    assigns distance value to zipcode

    Args:
        zipcode (int): user zipcode

    Returns:
        int or none: numbers corresponding to zipcode area or if zopecode is not in range
    """
    if 1 <= zipcode <= 6999:
        return 1
    elif 7000 <= zipcode <= 19999:
        return 2
    elif 20000 <= zipcode <= 35999:
        return 3
    elif 36000 <= zipcode <= 62999:
        return 4
    elif 63000 <= zipcode <= 84999:
        return 5
    elif 85000 <= zipcode <= 99999:
        return 6
    return None
    

def get_distance(start, end):
    """
    Calculates # of postal codes between two zip codes

    Args:
        start (int): Starting zip code.
        end (int): Ending zip code.

    Returns:
        int or none: zones traveled or if zip code is invalid
    """
    start_zone = get_zone(start)
    end_zone = get_zone(end)

    if start_zone is None or end_zone is None:
        return None

    return abs(start_zone - end_zone)


def get_price(mailing_data):
    """
    runs functions and gets price of mail using mailing data
    
    Args:
        mailing_data (list): length, height, thickness, start, end
    
    Returns:
        price (int): price using mailing data
    
    """
    length, height, thickness, start_zip, end_zip = get_data(mailing_data)

    size = get_size(length, height, thickness)
    zones = get_distance(start_zip, end_zip)

    if size == "unmailable" or zones is None:
        return None

    if size == "regular post card":
        price = 0.20 + (0.03 * zones)
    elif size == "large post card":
        price = 0.37 + (0.03 * zones)
    elif size == "envelope":
        price = 0.37 + (0.04 * zones)
    elif size == "large envelope":
        price = 0.60 + (0.05 * zones)
    elif size == "package":
        price = 2.95 + (0.25 * zones)
    elif size == "large package":
        price = 3.95 + (0.35 * zones)

    return price


def main():
    """
    asks for 5 inputs of mailing data and gives price
    """
    for i in range(5):                                                              #for 5 inputs
        while True:
            mailing_data = input("Enter data: ").replace(",", " ").split()          #asks for mailing data and turns into list

            if len(mailing_data) != 5:                                              #if dont have 5 pieces of data
                print("Please enter all information.")
                continue

            try:                                                                    #tries to get price
                price = get_price(mailing_data)
                break
            except ValueError:                                                      #if errors
                print("Invalid input.")

        if price is None:                                                           #if unmailable
            print("UNMAILABLE")                                                 
        else:                                                                       #if mailable
            formatted_price = f"{price:.2f}"                                        #converts to string with 2 decimals
            if price < 1:                                                           #if price is less than one
                formatted_price = formatted_price.lstrip("0")                       #take away 0 infront if decimal
            print(formatted_price)                                                  #display


main()