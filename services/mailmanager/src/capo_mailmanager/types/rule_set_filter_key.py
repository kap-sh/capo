"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleSetFilterKey``."""

from typing import Literal, TypeAlias

RuleSetFilterKey: TypeAlias = Literal["CONTAINS_ACTION_TYPE",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RuleSetFilterKey) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RuleSetFilterKey) -> str:
    return value
