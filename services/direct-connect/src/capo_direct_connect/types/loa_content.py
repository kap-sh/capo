"""Generated from Smithy shape ``com.amazonaws.directconnect#LoaContent``."""

import base64
from typing import TypeAlias

LoaContent: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> LoaContent:
    return base64.b64decode(data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LoaContent) -> LoaContent:
    return data
