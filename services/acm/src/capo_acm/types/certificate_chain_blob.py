"""Generated from Smithy shape ``com.amazonaws.acm#CertificateChainBlob``."""

import base64
from typing import TypeAlias

CertificateChainBlob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateChainBlob) -> str:
    return base64.b64encode(value).decode("ascii")
