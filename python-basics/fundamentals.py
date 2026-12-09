def check_status(devices):
    for name, online in devices.items():
        print(f"{name}: {'Online' if online else 'Offline'}")

check_status({"Router": True, "Arduino": True, "Server": False})
