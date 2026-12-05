"""HTTPS dla telefonu: przeglądarka w telefonie udostępnia GPS tylko stronie otwartej przez https://.

Przy pierwszym uruchomieniu tworzymy własny (samopodpisany) certyfikat w data/https/.
Przeglądarka ostrzeże, że certyfikat jest nieznany - raz klikamy "Zaawansowane -> przejdź dalej".
Certyfikat zostaje na dysku, więc ostrzeżenie nie wraca po każdym restarcie.
"""
from __future__ import annotations

import datetime as dt
import ipaddress
import socket
from pathlib import Path

HOTSPOT_IP = "10.42.0.1"   # adres Raspberry Pi we własnej sieci Wi-Fi (hotspot NetworkManagera)


def local_ips() -> list[str]:
    """Adresy IPv4 tego komputera w sieciach lokalnych (do wypisania linku dla telefonu)."""
    ips: set[str] = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ips.add(info[4][0])
    except OSError:
        pass
    try:   # adres używany do wyjścia na zewnątrz (nic nie wysyła, działa też bez internetu, gdy jest sieć)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            ips.add(s.getsockname()[0])
    except OSError:
        pass
    return sorted(ip for ip in ips if not ip.startswith("127."))


def ensure_cert(data_dir: Path) -> tuple[str, str]:
    """Zwraca (cert.pem, key.pem); tworzy je przy pierwszym uruchomieniu."""
    d = Path(data_dir) / "https"
    cert_path, key_path = d / "cert.pem", d / "key.pem"
    if cert_path.exists() and key_path.exists():
        return str(cert_path), str(key_path)

    try:
        from cryptography import x509
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import ec
        from cryptography.x509.oid import NameOID
    except ImportError as e:
        raise SystemExit("Do --https potrzebny jest pakiet cryptography: pip install -r requirements.txt") from e

    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Stacja LoRa SOS")])
    host = socket.gethostname()
    alt: list[x509.GeneralName] = [x509.DNSName("localhost"), x509.DNSName(host), x509.DNSName(f"{host}.local")]
    for ip in {"127.0.0.1", HOTSPOT_IP, *local_ips()}:
        alt.append(x509.IPAddress(ipaddress.ip_address(ip)))
    cert = (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        # Stałe daty: zegar Raspberry bez internetu może się mylić, a certyfikat ma działać mimo to
        .not_valid_before(dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc))
        .not_valid_after(dt.datetime(2036, 1, 1, tzinfo=dt.timezone.utc))
        .add_extension(x509.SubjectAlternativeName(alt), critical=False)
        .sign(key, hashes.SHA256())
    )
    d.mkdir(parents=True, exist_ok=True)
    key_path.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                           serialization.NoEncryption()))
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    return str(cert_path), str(key_path)
