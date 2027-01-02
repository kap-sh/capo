"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EffectivePreferredResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.effective_preferred_resource

EffectivePreferredResources: TypeAlias = list[
    "capo_compute_optimizer.types.effective_preferred_resource.EffectivePreferredResource"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EffectivePreferredResources:
    import capo_compute_optimizer.types.effective_preferred_resource

    out: EffectivePreferredResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.effective_preferred_resource._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EffectivePreferredResources:
    import capo_compute_optimizer.types.effective_preferred_resource

    out: EffectivePreferredResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.effective_preferred_resource._deserialize_cbor(
                item
            )
        )
    return out
