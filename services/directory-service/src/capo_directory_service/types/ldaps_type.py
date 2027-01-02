"""Generated from Smithy shape ``com.amazonaws.directoryservice#LDAPSType``."""

from typing import Literal, TypeAlias

LDAPSType: TypeAlias = Literal["Client",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LDAPSType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LDAPSType) -> str:
    return value
