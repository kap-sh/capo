"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#InferredWorkloadTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.inferred_workload_type

InferredWorkloadTypes: TypeAlias = list[
    "capo_compute_optimizer.types.inferred_workload_type.InferredWorkloadType"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InferredWorkloadTypes:
    import capo_compute_optimizer.types.inferred_workload_type

    out: InferredWorkloadTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.inferred_workload_type._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InferredWorkloadTypes:
    import capo_compute_optimizer.types.inferred_workload_type

    out: InferredWorkloadTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.inferred_workload_type._deserialize_cbor(item)
        )
    return out
