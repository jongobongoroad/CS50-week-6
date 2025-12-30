import cs50


def main():
    letters_count = 0  # incremental letters counter
    # incremental words counter (start at 1 to take in account the last word without a space)
    words_count = 1
    sentences_count = 0  # incremental sentences counter
    text = cs50.get_string("Text: ")  # get text to grade
    for c in text:  # iterate over each character of the text
        if c == " ":  # if it's a space previously there was a word
            words_count += 1  # so we increment the corresponding counter
        elif c == "." or c == "!" or c == "?":  # if it's puntcuation character previously there was a sentence
            sentences_count += 1  # so we increment the corresponding counter
        elif c.isalpha():  # if it's a letter of the alphabet
            letters_count += 1  # we increment the corresponding counter
    # Coleman-Liau index's l variable (average number of letters per 100 words)
    l = letters_count / words_count * 100
    # Coleman-Liau index's s variable (average number of sentences per 100 words)
    s = sentences_count / words_count * 100
    coleman_liau_index = round(0.0588 * l - 0.296 * s - 15.8)  # Coleman-Liau index computed
    if coleman_liau_index < 1:  # check the Coleman-Liau index grade for simple text
        print("Before Grade 1")  # print the grade
    elif coleman_liau_index > 16:  # check the Coleman-Liau index grade for complex text
        print("Grade 16+")  # print the grade
    else:  # by process of exclusion it's relatively normal text graded from 1 to 16
        print("Grade", coleman_liau_index)  # print the grade


main()
