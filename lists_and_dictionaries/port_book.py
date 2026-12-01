
# port_book.py
# This program looks up network port numbers and identifies
# their services, while counting known and unknown ports.

SERVICES = {
    22: "ssh",
    25: "smtp",
    53: "dns",
    80: "http",
    443: "https"
}


def describe(port):
    """Return the service name or unknown for a given port."""
    return SERVICES.get(port, "unknown")


unknowns = []
known = 0
unknown = 0

port = input("Port (or done): ")

while port != "done":
    if not port.isdigit():
        print("Not a number.")
    else:
        port = int(port)
        service = describe(port)

        print(f"{port}: {service}")

        if service == "unknown":
            unknown += 1
            unknowns.append(port)
        else:
            known += 1

    port = input("Port (or done): ")

print(f"Known: {known}, Unknown: {unknown}")
print(f"Unknown ports: {sorted(unknowns)}")
