"""Generated from Smithy shape ``com.amazonaws.servicediscovery#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.filter_value

FilterValues: TypeAlias = list["capo_servicediscovery.types.filter_value.FilterValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterValues) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterValues) -> list:
    return list(value)
