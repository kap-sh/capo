"""Generated from Smithy shape ``com.amazonaws.translate#DocumentContent``."""

import base64
from typing import TypeAlias

DocumentContent: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentContent) -> str:
    return base64.b64encode(value).decode("ascii")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DocumentContent) -> DocumentContent:
    return value
