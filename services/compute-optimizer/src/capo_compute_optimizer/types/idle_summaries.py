"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.idle_summary

IdleSummaries: TypeAlias = list["capo_compute_optimizer.types.idle_summary.IdleSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> IdleSummaries:
    import capo_compute_optimizer.types.idle_summary

    out: IdleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.idle_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> IdleSummaries:
    import capo_compute_optimizer.types.idle_summary

    out: IdleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_compute_optimizer.types.idle_summary._deserialize_cbor(item))
    return out
