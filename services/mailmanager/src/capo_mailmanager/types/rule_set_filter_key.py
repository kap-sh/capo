"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleSetFilterKey``."""

from typing import Literal, TypeAlias, cast

RuleSetFilterKey: TypeAlias = Literal["CONTAINS_ACTION_TYPE",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RuleSetFilterKey) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> RuleSetFilterKey:
    return cast(RuleSetFilterKey, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RuleSetFilterKey) -> str:
    return value


def deserialize_cbor(data: str) -> RuleSetFilterKey:
    return cast(RuleSetFilterKey, data)
