# ip_counter.py


def count_ips(ips):
    """return a dictionary: IP -> number of occurrences"""
    counts = {}
    for item in ips:
            counts[item] = counts.get(item,0)+1
    return counts

def most_frequent(counts):
    """return the most freqant ip and the number of its counts"""
    most_frequents = 0
    cnt = 0
    for ip in sorted(counts):
        if counts[ip] > cnt:
              most_frequents = ip
              cnt = counts[ip]
    return most_frequents,cnt


ips = input("IP addresses: ").split()

if not ips:
    print("No addresses.")
else:
    counts = count_ips(ips)

    print("Total:", len(ips))
    print("Unique:", len(counts))

    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")

    ip, count = most_frequent(counts)
    print(f"Most frequent: {ip} ({count})")