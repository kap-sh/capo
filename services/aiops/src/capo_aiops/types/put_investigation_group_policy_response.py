"""Generated from Smithy shape ``com.amazonaws.aiops#PutInvestigationGroupPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.investigation_group_arn


class PutInvestigationGroupPolicyResponse(TypedDict, closed=True):
    investigation_group_arn: NotRequired[
        "capo_aiops.types.investigation_group_arn.InvestigationGroupArn"
    ]
    """<p>The ARN of the investigation group that will use this policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutInvestigationGroupPolicyResponse:
    out: PutInvestigationGroupPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("investigationGroupArn") is not None:
        out["investigation_group_arn"] = data["investigationGroupArn"]
    return out
