"""Generated from Smithy shape ``com.amazonaws.datasync#KerberosKeytabFile``."""

import base64
from typing import TypeAlias

KerberosKeytabFile: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KerberosKeytabFile) -> str:
    return base64.b64encode(value).decode("ascii")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: KerberosKeytabFile) -> KerberosKeytabFile:
    return value
