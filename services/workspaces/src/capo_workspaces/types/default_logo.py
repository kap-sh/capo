"""Generated from Smithy shape ``com.amazonaws.workspaces#DefaultLogo``."""

import base64
from typing import TypeAlias

DefaultLogo: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DefaultLogo) -> str:
    return base64.b64encode(value).decode("ascii")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DefaultLogo) -> DefaultLogo:
    return value
