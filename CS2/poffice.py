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
    gets user starts and end zip code and checks if in correct format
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
    for i in range(5):
        while True:
            mailing_data = input("Enter data: ").replace(",", " ").split()

            if len(mailing_data) != 5:
                print("Please enter all information.")
                continue

            try:
                price = get_price(mailing_data)
                break
            except ValueError:
                print("Invalid input.")

        if price is None:
            print("UNMAILABLE")
        else:
            formatted_price = f"{price:.2f}"
            if price < 1:
                formatted_price = formatted_price.lstrip("0")
            print(formatted_price)


main()