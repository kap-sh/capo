"""Generated from Smithy shape ``com.amazonaws.aiops#GetInvestigationGroupPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.investigation_group_arn
    import capo_aiops.types.investigation_group_policy_document


class GetInvestigationGroupPolicyResponse(TypedDict, closed=True):
    investigation_group_arn: NotRequired[
        "capo_aiops.types.investigation_group_arn.InvestigationGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the investigation group that you want to view the policy of.</p>"""
    policy: NotRequired[
        "capo_aiops.types.investigation_group_policy_document.InvestigationGroupPolicyDocument"
    ]
    """<p>The policy, in JSON format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInvestigationGroupPolicyResponse:
    out: GetInvestigationGroupPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("investigationGroupArn") is not None:
        out["investigation_group_arn"] = data["investigationGroupArn"]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
