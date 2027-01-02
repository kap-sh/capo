"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#GroupByAttribute``."""

from typing import Literal, TypeAlias

GroupByAttribute: TypeAlias = Literal[
    "TARGET_ID",
    "REGION",
    "RESOURCE_TYPE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroupByAttribute) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GroupByAttribute) -> str:
    return value
