import csv
import sys


def main():
    if len(sys.argv) != 3: # check if number of argumments is correct
        print("Usage: python dna.py database.csv sequence.txt") # and if not guide the user on how to use the script
    # TODO: Read database file into a variable
    db_keys = [] # used to store the key names (every column's name of the csv)
    database = [] # used to store all the persons data
    with open(sys.argv[1]) as db: # open database (a file .csv)
        reader = csv.DictReader(db) # read it as a dictionary using python's csv library
        db_keys = reader.fieldnames # store the name of each column of the csv
        for row in reader: # for each row of the csv
            database.append(row) # add the corresponding person to the database
    # TODO: Read DNA sequence file into a variable
    sequence = "" # used to store the sequence of STRs
    with open(sys.argv[2]) as sq: # open the file containing the sequence of STRs
        sequence = sq.read() # read it and store it
    # TODO: Find longest match of each STR in DNA sequence
    matches = {} # used to store all the matches
    for key in db_keys: # for each STR
        if key != "name": # (skip the name key)
            matches[key] = longest_match(sequence, key) # and find longest match using provided function
    # TODO: Check database for matching profiles
    for person in database: # for each person in the database
        for STR in matches: # and for each STR compare match
            if int(person[STR]) != matches[STR]: # if one doesn't match
                break # stop checking current person
        else:
            print(person[db_keys[0]]) # print the name of the person matching (db_key[0] == "name")
            break
    else:
        print("No match") # print no match found
    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
