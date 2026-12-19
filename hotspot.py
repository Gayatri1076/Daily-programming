import subprocess

def start_linux_hotspot(ssid, password, interface="wlan0"):
    cmd = [
        "sudo", "nmcli", "device", "wifi", "hotspot",
        "ifname", interface,
        "ssid", ssid,
        "password", password
    ]
    subprocess.run(cmd, check=True)
    print(f"Hotspot '{ssid}' is active on {interface}.")

def stop_linux_hotspot(interface="wlan0"):
    subprocess.run(["sudo", "nmcli", "device", "disconnect", interface], check=True)
    print("Hotspot stopped.")
