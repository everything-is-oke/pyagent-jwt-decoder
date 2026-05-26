"""JWT token analyzer that decodes payloads, verifies signatures, detects common vulnerabilities like algorithm confusion"""

from .core import JwtDecoder

__all__ = ["JwtDecoder"]
__version__ = "1.0.0"
