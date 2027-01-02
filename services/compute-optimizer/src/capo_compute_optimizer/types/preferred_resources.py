"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#PreferredResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.preferred_resource

PreferredResources: TypeAlias = list[
    "capo_compute_optimizer.types.preferred_resource.PreferredResource"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PreferredResources) -> list:
    import capo_compute_optimizer.types.preferred_resource

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.preferred_resource._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PreferredResources) -> list:
    import capo_compute_optimizer.types.preferred_resource

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.preferred_resource._serialize_cbor(item)
        )
    return out
