"""Generated from Smithy shape ``com.amazonaws.fms#PolicyComplianceStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.policy_compliance_status

PolicyComplianceStatusList: TypeAlias = list[
    "capo_fms.types.policy_compliance_status.PolicyComplianceStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PolicyComplianceStatusList:
    import capo_fms.types.policy_compliance_status

    out: PolicyComplianceStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.policy_compliance_status._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PolicyComplianceStatusList:
    import capo_fms.types.policy_compliance_status

    out: PolicyComplianceStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.policy_compliance_status._deserialize_cbor(item))
    return out
