"""Generated from Smithy shape ``com.amazonaws.directoryservice#LDAPSStatus``."""

from typing import Literal, TypeAlias, cast

LDAPSStatus: TypeAlias = Literal[
    "Enabling",
    "Enabled",
    "EnableFailed",
    "Disabled",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> LDAPSStatus:
    return cast(LDAPSStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> LDAPSStatus:
    return cast(LDAPSStatus, data)
