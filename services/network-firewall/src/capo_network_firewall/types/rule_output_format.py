"""Generated from Smithy shape ``com.amazonaws.networkfirewall#RuleOutputFormat``."""

from typing import Literal, TypeAlias

RuleOutputFormat: TypeAlias = Literal[
    "FIREWALL_RULES",
    "RULES_STRING",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RuleOutputFormat) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RuleOutputFormat) -> str:
    return value
