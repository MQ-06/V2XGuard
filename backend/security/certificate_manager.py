from typing import Dict, Optional
from datetime import datetime, timedelta
import uuid
from .authentication import DigitalSignature


class Certificate:
    def __init__(self, entity_id: str, public_key_pem: bytes, issuer: str = "V2XGuard_CA"):
        self.id = str(uuid.uuid4())
        self.entity_id = entity_id
        self.public_key_pem = public_key_pem
        self.issuer = issuer
        self.issued_at = datetime.now()
        self.expires_at = self.issued_at + timedelta(days=365)
        self.revoked = False
    
    def is_valid(self) -> bool:
        return not self.revoked and datetime.now() < self.expires_at
    
    def to_dict(self):
        return {
            "id": self.id,
            "entity_id": self.entity_id,
            "issuer": self.issuer,
            "issued_at": self.issued_at.isoformat(),
            "expires_at": self.expires_at.isoformat(),
            "revoked": self.revoked
        }


class CertificateAuthority:
    def __init__(self):
        self.certificates: Dict[str, Certificate] = {}
        self.signature = DigitalSignature()
    
    def issue_certificate(self, entity_id: str, public_key_pem: bytes) -> Certificate:
        """Issue a new certificate"""
        cert = Certificate(entity_id, public_key_pem, issuer="V2XGuard_CA")
        self.certificates[cert.id] = cert
        return cert
    
    def revoke_certificate(self, cert_id: str):
        """Revoke a certificate"""
        if cert_id in self.certificates:
            self.certificates[cert_id].revoked = True
    
    def get_certificate(self, entity_id: str) -> Optional[Certificate]:
        """Get certificate for entity"""
        for cert in self.certificates.values():
            if cert.entity_id == entity_id and cert.is_valid():
                return cert
        return None
    
    def validate_certificate(self, cert_id: str) -> bool:
        """Validate certificate"""
        cert = self.certificates.get(cert_id)
        return cert is not None and cert.is_valid()

