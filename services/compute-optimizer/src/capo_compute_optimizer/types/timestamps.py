"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#Timestamps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.timestamp

Timestamps: TypeAlias = list["capo_compute_optimizer.types.timestamp.Timestamp"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Timestamps:
    import capo_compute_optimizer.types.timestamp

    out: Timestamps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.timestamp._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Timestamps:
    import capo_compute_optimizer.types.timestamp

    out: Timestamps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_compute_optimizer.types.timestamp._deserialize_cbor(item))
    return out
