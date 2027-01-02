"""Generated from Smithy shape ``com.amazonaws.gamelift#ZipBlob``."""

import base64
from typing import TypeAlias

ZipBlob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ZipBlob) -> str:
    return base64.b64encode(value).decode("ascii")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ZipBlob) -> ZipBlob:
    return value
