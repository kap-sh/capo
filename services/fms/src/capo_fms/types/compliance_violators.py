"""Generated from Smithy shape ``com.amazonaws.fms#ComplianceViolators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.compliance_violator

ComplianceViolators: TypeAlias = list[
    "capo_fms.types.compliance_violator.ComplianceViolator"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComplianceViolators:
    import capo_fms.types.compliance_violator

    out: ComplianceViolators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.compliance_violator._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ComplianceViolators:
    import capo_fms.types.compliance_violator

    out: ComplianceViolators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.compliance_violator._deserialize_cbor(item))
    return out
