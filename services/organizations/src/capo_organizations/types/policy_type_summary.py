"""Generated from Smithy shape ``com.amazonaws.organizations#PolicyTypeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.policy_type
    import capo_organizations.types.policy_type_status


class PolicyTypeSummary(TypedDict, closed=True):
    type: NotRequired["capo_organizations.types.policy_type.PolicyType"]
    """<p>The name of the policy type.</p>"""
    status: NotRequired["capo_organizations.types.policy_type_status.PolicyTypeStatus"]
    """<p>The status of the policy type as it relates to the associated root. To attach a policy of the specified type to a root or to an OU or account in that root, it must be available in the organization and enabled for that root.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PolicyTypeSummary:
    out: PolicyTypeSummary = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_organizations.types.policy_type

        out["type"] = capo_organizations.types.policy_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Status") is not None:
        import capo_organizations.types.policy_type_status

        out["status"] = (
            capo_organizations.types.policy_type_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
