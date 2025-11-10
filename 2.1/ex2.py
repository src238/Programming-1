# arg1 = firstname list, arg2 = lastname list, domain = domain name to be appended to the end of the email (default "@exeter.ac.uk")
def email_addresses(first, last, domain="@exeter.ac.uk"):
    emails = []
    # iterate through first and last
    for i in range(len(first)):
        # format email
        emails.append(first[i][0].lower() + '.' + last[i].lower() + domain)
    return emails
