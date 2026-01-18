# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.


def count_valid_emails(emails):
    if not emails:
        return 0

    count = 0

    for email in emails:
        if not isinstance(email, str):
            continue

        email = email.strip()

        if "@" in email and email.count("@") == 1:
            local, domain = email.split("@")

            if local and domain:
                count += 1

    return count
