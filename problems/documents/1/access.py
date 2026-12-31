import people


def can_open(person, document):
    """The owner can open a document, and so can their team if it's a team document."""
    if document.owner == person:
        return True
    return document.team is not None and document.team == people.team(person)
