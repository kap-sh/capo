"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#AutoEnrollMemberAccounts``."""

from typing import Literal, TypeAlias, cast

AutoEnrollMemberAccounts: TypeAlias = Literal[
    "All",
    "None",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AutoEnrollMemberAccounts) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> AutoEnrollMemberAccounts:
    return cast(AutoEnrollMemberAccounts, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AutoEnrollMemberAccounts) -> str:
    return value


def deserialize_cbor(data: str) -> AutoEnrollMemberAccounts:
    return cast(AutoEnrollMemberAccounts, data)
