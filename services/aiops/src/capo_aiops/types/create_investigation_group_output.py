"""Generated from Smithy shape ``com.amazonaws.aiops#CreateInvestigationGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.investigation_group_arn


class CreateInvestigationGroupOutput(TypedDict, closed=True):
    arn: NotRequired["capo_aiops.types.investigation_group_arn.InvestigationGroupArn"]
    """<p>The ARN of the investigation group that you just created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateInvestigationGroupOutput:
    out: CreateInvestigationGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
