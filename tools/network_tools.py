"""
Network, internet connectivity, diagnostics, and wireless tools.
"""

import socket
import subprocess
import requests
import psutil
import json
import ssl


def get_local_ip() -> dict:
    """Get internal local IP address of the machine."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return {"status": "success", "local_ip": ip, "message": f"Local IP: {ip}"}


def get_public_ip() -> dict:
    """Fetch external public IP address and ISP details."""
    try:
        r = requests.get("https://api.ipify.org?format=json", timeout=6)
        ip = r.json().get("ip")
        return {"status": "success", "public_ip": ip, "message": f"Public IP: {ip}"}
    except Exception as e:
        return {"status": "error", "message": f"Could not determine public IP: {e}"}


def ping_host(host: str = "8.8.8.8", count: int = 3) -> dict:
    """Ping a remote hostname or IP address."""
    cmd = ["ping", "-n", str(count), host]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return {
        "status": "success" if res.returncode == 0 else "error",
        "host": host,
        "output": res.stdout.strip(),
        "message": f"Ping to {host} {'successful' if res.returncode == 0 else 'failed'}"
    }


def traceroute_host(host: str = "google.com") -> dict:
    """Trace route to a remote hostname (tracert)."""
    cmd = ["tracert", "-d", "-h", "10", host]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    return {"status": "success", "output": res.stdout[:2000], "message": res.stdout[:300]}


def dns_lookup(domain: str) -> dict:
    """Resolve IPv4 address for a domain name."""
    try:
        ips = socket.gethostbyname_ex(domain)[2]
        return {"status": "success", "domain": domain, "ips": ips, "message": f"{domain} -> {', '.join(ips)}"}
    except Exception as e:
        return {"status": "error", "message": f"DNS resolution failed: {e}"}


def reverse_dns(ip: str) -> dict:
    """Perform reverse DNS lookup on an IP address."""
    try:
        host = socket.gethostbyaddr(ip)[0]
        return {"status": "success", "ip": ip, "hostname": host, "message": f"{ip} -> {host}"}
    except Exception as e:
        return {"status": "error", "message": f"Reverse DNS failed: {e}"}


def check_port_open(host: str, port: int, timeout: float = 3.0) -> dict:
    """Check if a specific TCP port is open on a host."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(float(timeout))
    try:
        res = s.connect_ex((host, int(port)))
        is_open = (res == 0)
        return {"status": "success", "host": host, "port": port, "is_open": is_open, "message": f"Port {port} on {host} is {'OPEN' if is_open else 'CLOSED'}"}
    finally:
        s.close()


def list_network_interfaces() -> dict:
    """List network adapters and addresses."""
    addrs = psutil.net_if_addrs()
    stats = psutil.net_if_stats()
    interfaces = []
    for iface, addr_list in addrs.items():
        st = stats.get(iface)
        is_up = st.isup if st else False
        speed = st.speed if st else 0
        ip_v4 = [a.address for a in addr_list if a.family == socket.AF_INET]
        interfaces.append({"name": iface, "is_up": is_up, "speed_mbps": speed, "ipv4": ip_v4})
    return {"status": "success", "interfaces": interfaces, "message": f"Found {len(interfaces)} interface(s)"}


def list_listening_ports(limit: int = 25) -> dict:
    """List active listening TCP ports and associated processes."""
    conns = psutil.net_connections(kind='inet')
    listening = []
    for c in conns:
        if c.status == psutil.CONN_LISTEN:
            listening.append({
                "port": c.laddr.port,
                "ip": c.laddr.ip,
                "pid": c.pid
            })
    listening.sort(key=lambda x: x["port"])
    return {"status": "success", "ports": listening[:int(limit)], "message": f"{len(listening)} open listening ports"}


def list_active_tcp_connections(limit: int = 25) -> dict:
    """List established outbound and inbound TCP connections."""
    conns = psutil.net_connections(kind='tcp')
    active = []
    for c in conns:
        if c.status == psutil.CONN_ESTABLISHED and c.raddr:
            active.append({
                "local": f"{c.laddr.ip}:{c.laddr.port}",
                "remote": f"{c.raddr.ip}:{c.raddr.port}",
                "pid": c.pid
            })
    return {"status": "success", "connections": active[:int(limit)], "message": f"{len(active)} active connection(s)"}


def flush_dns_cache() -> dict:
    """Flush Windows local DNS resolver cache (ipconfig /flushdns)."""
    res = subprocess.run(["ipconfig", "/flushdns"], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout.strip(), "message": "DNS cache flushed."}


def check_internet_connection() -> dict:
    """Verify if machine has active global Internet access."""
    try:
        r = requests.get("https://1.1.1.1", timeout=3)
        return {"status": "success", "internet_available": True, "message": "Internet connection is ACTIVE"}
    except Exception:
        return {"status": "success", "internet_available": False, "message": "No internet access detected"}


def check_website_status(url: str) -> dict:
    """Check HTTP response code and latency for a website."""
    if not url.startswith("http"):
        url = "https://" + url
    try:
        r = requests.get(url, timeout=8)
        return {
            "status": "success",
            "url": url,
            "status_code": r.status_code,
            "response_time_ms": int(r.elapsed.total_seconds() * 1000),
            "message": f"{url} responded with HTTP {r.status_code} ({int(r.elapsed.total_seconds() * 1000)}ms)"
        }
    except Exception as e:
        return {"status": "error", "message": f"Website check failed: {e}"}


def get_ssl_certificate_info(hostname: str, port: int = 443) -> dict:
    """Retrieve SSL certificate expiration date and issuer for a domain."""
    ctx = ssl.create_default_context()
    with ctx.wrap_socket(socket.socket(), server_hostname=hostname) as s:
        s.settimeout(5.0)
        s.connect((hostname, int(port)))
        cert = s.getpeercert()
        subject = dict(x[0] for x in cert.get('subject', ()))
        issuer = dict(x[0] for x in cert.get('issuer', ()))
        return {
            "status": "success",
            "hostname": hostname,
            "common_name": subject.get('commonName'),
            "issuer": issuer.get('organizationName'),
            "valid_from": cert.get('notBefore'),
            "valid_until": cert.get('notAfter'),
            "message": f"Cert valid until: {cert.get('notAfter')}"
        }


def get_ip_geolocation(ip: str = "") -> dict:
    """Look up geographic location for an IP address."""
    target = f"/{ip}" if ip else ""
    try:
        r = requests.get(f"https://ipapi.co{target}/json/", timeout=6)
        data = r.json()
        return {
            "status": "success",
            "ip": data.get("ip"),
            "city": data.get("city"),
            "region": data.get("region"),
            "country": data.get("country_name"),
            "org": data.get("org"),
            "message": f"{data.get('city')}, {data.get('country_name')} ({data.get('org')})"
        }
    except Exception as e:
        return {"status": "error", "message": f"Geolocation lookup failed: {e}"}


def get_network_io_counters() -> dict:
    """Get total network bytes sent, received, packets and errors."""
    io = psutil.net_io_counters()
    return {
        "status": "success",
        "bytes_sent_mb": round(io.bytes_sent / (1024**2), 2),
        "bytes_recv_mb": round(io.bytes_recv / (1024**2), 2),
        "packets_sent": io.packets_sent,
        "packets_recv": io.packets_recv,
        "message": f"Sent: {round(io.bytes_sent / (1024**2), 2)}MB, Recv: {round(io.bytes_recv / (1024**2), 2)}MB"
    }


def wifi_list_networks() -> dict:
    """Scan and list available Wi-Fi networks in vicinity."""
    res = subprocess.run(["netsh", "wlan", "show", "networks"], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout[:2000], "message": res.stdout[:400]}


def wifi_show_interfaces() -> dict:
    """Show details of local Wi-Fi wireless adapters and states."""
    res = subprocess.run(["netsh", "wlan", "show", "interfaces"], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout.strip(), "message": res.stdout[:300]}


def wifi_show_profiles() -> dict:
    """List saved Wi-Fi network profiles on this computer."""
    res = subprocess.run(["netsh", "wlan", "show", "profiles"], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout.strip(), "message": res.stdout[:300]}


def download_file_from_url(url: str, output_path: str) -> dict:
    """Download a file from the web directly to local disk."""
    r = requests.get(url, stream=True, timeout=20)
    r.raise_for_status()
    with open(output_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
    return {"status": "success", "file_path": output_path, "message": f"Downloaded file to {output_path}"}


def fetch_http_headers(url: str) -> dict:
    """Fetch HTTP response headers for a URL."""
    if not url.startswith("http"):
        url = "https://" + url
    r = requests.head(url, timeout=8)
    return {"status": "success", "headers": dict(r.headers), "message": f"HTTP {r.status_code}"}
