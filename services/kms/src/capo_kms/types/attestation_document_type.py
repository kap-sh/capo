"""Generated from Smithy shape ``com.amazonaws.kms#AttestationDocumentType``."""

import base64
from typing import TypeAlias

AttestationDocumentType: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttestationDocumentType) -> str:
    return base64.b64encode(value).decode("ascii")
