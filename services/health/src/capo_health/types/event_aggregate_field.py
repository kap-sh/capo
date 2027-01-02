"""Generated from Smithy shape ``com.amazonaws.health#eventAggregateField``."""

from typing import Literal, TypeAlias

eventAggregateField: TypeAlias = Literal["eventTypeCategory",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: eventAggregateField) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: eventAggregateField) -> str:
    return value
