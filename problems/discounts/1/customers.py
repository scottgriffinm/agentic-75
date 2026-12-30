def account(email):
    """People type their email in different ways. This is the one we store."""
    return email.strip().lower()
