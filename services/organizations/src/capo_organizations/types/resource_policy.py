"""Generated from Smithy shape ``com.amazonaws.organizations#ResourcePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.resource_policy_content
    import capo_organizations.types.resource_policy_summary


class ResourcePolicy(TypedDict, closed=True):
    resource_policy_summary: NotRequired[
        "capo_organizations.types.resource_policy_summary.ResourcePolicySummary"
    ]
    """<p>A structure that contains resource policy ID and Amazon Resource Name (ARN).</p>"""
    content: NotRequired[
        "capo_organizations.types.resource_policy_content.ResourcePolicyContent"
    ]
    """<p>The policy text of the resource policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourcePolicy:
    out: ResourcePolicy = {}  # type: ignore[typeddict-item]
    if data.get("ResourcePolicySummary") is not None:
        import capo_organizations.types.resource_policy_summary

        out["resource_policy_summary"] = (
            capo_organizations.types.resource_policy_summary._deserialize_aws_json_1_1(
                data["ResourcePolicySummary"]
            )
        )
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    return out
