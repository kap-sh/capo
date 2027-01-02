"""Generated from Smithy shape ``com.amazonaws.organizations#Policy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.policy_content
    import capo_organizations.types.policy_summary


class Policy(TypedDict, closed=True):
    policy_summary: NotRequired["capo_organizations.types.policy_summary.PolicySummary"]
    """<p>A structure that contains additional details about the policy.</p>"""
    content: NotRequired["capo_organizations.types.policy_content.PolicyContent"]
    """<p>The text content of the policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Policy:
    out: Policy = {}  # type: ignore[typeddict-item]
    if data.get("PolicySummary") is not None:
        import capo_organizations.types.policy_summary

        out["policy_summary"] = (
            capo_organizations.types.policy_summary._deserialize_aws_json_1_1(
                data["PolicySummary"]
            )
        )
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    return out
