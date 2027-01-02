"""Generated from Smithy shape ``com.amazonaws.aiops#ListInvestigationGroupsModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.investigation_group_arn
    import capo_aiops.types.string_with_pattern_and_length_limits


class ListInvestigationGroupsModel(TypedDict, closed=True):
    arn: NotRequired["capo_aiops.types.investigation_group_arn.InvestigationGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the investigation group.</p>"""
    name: NotRequired[
        "capo_aiops.types.string_with_pattern_and_length_limits.StringWithPatternAndLengthLimits"
    ]
    """<p>The name of the investigation group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInvestigationGroupsModel:
    out: ListInvestigationGroupsModel = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
