"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleDimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.idle_dimension

IdleDimensions: TypeAlias = list[
    "capo_compute_optimizer.types.idle_dimension.IdleDimension"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> IdleDimensions:
    import capo_compute_optimizer.types.idle_dimension

    out: IdleDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.idle_dimension._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> IdleDimensions:
    import capo_compute_optimizer.types.idle_dimension

    out: IdleDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_compute_optimizer.types.idle_dimension._deserialize_cbor(item))
    return out
