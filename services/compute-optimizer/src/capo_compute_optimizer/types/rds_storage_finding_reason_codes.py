"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSStorageFindingReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rds_storage_finding_reason_code

RDSStorageFindingReasonCodes: TypeAlias = list[
    "capo_compute_optimizer.types.rds_storage_finding_reason_code.RDSStorageFindingReasonCode"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RDSStorageFindingReasonCodes:
    import capo_compute_optimizer.types.rds_storage_finding_reason_code

    out: RDSStorageFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rds_storage_finding_reason_code._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RDSStorageFindingReasonCodes:
    import capo_compute_optimizer.types.rds_storage_finding_reason_code

    out: RDSStorageFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rds_storage_finding_reason_code._deserialize_cbor(
                item
            )
        )
    return out
