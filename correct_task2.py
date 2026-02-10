def count_valid_emails(emails):
    count = 0

    for email in emails:
        if not isinstance(email, str):
            continue
        candidate = email.strip()
        if " " in candidate:
            continue
        if candidate.count("@") != 1:
            continue
        local, domain = candidate.split("@")
        if not local or not domain:
            continue
        count += 1

    return count
