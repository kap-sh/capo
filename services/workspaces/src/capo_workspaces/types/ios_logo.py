"""Generated from Smithy shape ``com.amazonaws.workspaces#IosLogo``."""

import base64
from typing import TypeAlias

IosLogo: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IosLogo) -> str:
    return base64.b64encode(value).decode("ascii")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IosLogo) -> IosLogo:
    return value
