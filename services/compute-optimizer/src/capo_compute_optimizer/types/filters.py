"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.filter

Filters: TypeAlias = list["capo_compute_optimizer.types.filter.Filter"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Filters) -> list:
    import capo_compute_optimizer.types.filter

    out: list = []
    for item in value:
        out.append(capo_compute_optimizer.types.filter._serialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Filters) -> list:
    import capo_compute_optimizer.types.filter

    out: list = []
    for item in value:
        out.append(capo_compute_optimizer.types.filter._serialize_cbor(item))
    return out
