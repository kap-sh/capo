"""Generated from Smithy shape ``com.amazonaws.acmpca#CsrBlob``."""

import base64
from typing import TypeAlias

CsrBlob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CsrBlob) -> str:
    return base64.b64encode(value).decode("ascii")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CsrBlob) -> CsrBlob:
    return value
