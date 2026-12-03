logs = [
    "192.168.1.1 200",
    "192.168.1.2 404",
    "192.168.1.1 200",
    "192.168.1.3 200",
    "192.168.1.2 200"
]
unique_ips = set()
request_count = {}
for line in logs:
    parts = line.split()
    ip = parts[0]
    status = parts[1]
    unique_ips.add(ip)
    if status == '200':
        if ip in request_count:
            request_count[ip] += 1
        else:
            request_count[ip] = 1
print("Уникальные IP:", unique_ips)
print("Успешные запросы:", request_count)