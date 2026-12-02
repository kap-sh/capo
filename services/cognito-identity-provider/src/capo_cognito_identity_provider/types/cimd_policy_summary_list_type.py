"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CIMDPolicySummaryListType``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_policy_summary_type

CIMDPolicySummaryListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.cimd_policy_summary_type.CIMDPolicySummaryType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CIMDPolicySummaryListType) -> list:
    import capo_cognito_identity_provider.types.cimd_policy_summary_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.cimd_policy_summary_type.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> CIMDPolicySummaryListType:
    import capo_cognito_identity_provider.types.cimd_policy_summary_type

    out: CIMDPolicySummaryListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.cimd_policy_summary_type.deserialize_aws_json_1_1(
                item
            )
        )
    return out


def redact_sensitive(value: CIMDPolicySummaryListType) -> list[Any]:
    import capo_cognito_identity_provider.types.cimd_policy_summary_type

    return [
        capo_cognito_identity_provider.types.cimd_policy_summary_type.redact_sensitive(
            item
        )
        for item in value
    ]
