"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#Gpus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.gpu

Gpus: TypeAlias = list["capo_compute_optimizer.types.gpu.Gpu"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Gpus:
    import capo_compute_optimizer.types.gpu

    out: Gpus = []
    for item in data:
        if item is None:
            continue
        out.append(capo_compute_optimizer.types.gpu._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Gpus:
    import capo_compute_optimizer.types.gpu

    out: Gpus = []
    for item in data:
        if item is None:
            continue
        out.append(capo_compute_optimizer.types.gpu._deserialize_cbor(item))
    return out
