# fix_the_accounts.py

EVENTS = [
    ("sara", "OK"),
    ("admin", "FAILED"),
    ("root", "FAILED"),
    ("admin", "FAILED"),
    ("sara", "FAILED"),
    ("admin", "OK"),
    ("omar", "OK")
]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""

    # semantic: counts must be initialized before the loop
    # otherwise previous counts are erased in every iteration.
    counts = {}

    for user, status in events:
        if status == "FAILED":
            # runtime: get() returns 0 if the user is not in the dictionary.
            # Direct indexing would raise a KeyError.
            counts[user] = counts.get(user, 0) + 1

    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""

    locked = []

    for user in counts:
        # semantic: use >= because the limit itself must qualify.
        if counts[user] >= limit:
            locked.append(user)

    # runtime: sort() returns None, while sorted() returns a sorted list.
    return sorted(locked)


def all_users(events):
    """Return the set of every user in events."""

    users = set()

    for event in events:
        # semantic: index 0 contains the username; index 1 contains status.
        users.add(event[0])

    return users


counts = count_failures(EVENTS)

for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")

print("Locked:", ", ".join(locked_users(counts)))

users = all_users(EVENTS)

print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))
