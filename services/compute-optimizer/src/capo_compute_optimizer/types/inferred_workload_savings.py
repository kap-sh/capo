"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#InferredWorkloadSavings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.inferred_workload_saving

InferredWorkloadSavings: TypeAlias = list[
    "capo_compute_optimizer.types.inferred_workload_saving.InferredWorkloadSaving"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InferredWorkloadSavings:
    import capo_compute_optimizer.types.inferred_workload_saving

    out: InferredWorkloadSavings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.inferred_workload_saving._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InferredWorkloadSavings:
    import capo_compute_optimizer.types.inferred_workload_saving

    out: InferredWorkloadSavings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.inferred_workload_saving._deserialize_cbor(
                item
            )
        )
    return out
