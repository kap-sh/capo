"""Generated from Smithy shape ``com.amazonaws.networkfirewall#StatefulRuleDirection``."""

from typing import Literal, TypeAlias, cast

StatefulRuleDirection: TypeAlias = Literal[
    "FORWARD",
    "ANY",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StatefulRuleDirection) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> StatefulRuleDirection:
    return cast(StatefulRuleDirection, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StatefulRuleDirection) -> str:
    return value


def _deserialize_cbor(data: str) -> StatefulRuleDirection:
    return cast(StatefulRuleDirection, data)
