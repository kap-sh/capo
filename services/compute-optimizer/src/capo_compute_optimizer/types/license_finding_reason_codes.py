"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LicenseFindingReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.license_finding_reason_code

LicenseFindingReasonCodes: TypeAlias = list[
    "capo_compute_optimizer.types.license_finding_reason_code.LicenseFindingReasonCode"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LicenseFindingReasonCodes:
    import capo_compute_optimizer.types.license_finding_reason_code

    out: LicenseFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.license_finding_reason_code._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LicenseFindingReasonCodes:
    import capo_compute_optimizer.types.license_finding_reason_code

    out: LicenseFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.license_finding_reason_code._deserialize_cbor(
                item
            )
        )
    return out
