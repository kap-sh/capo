"""Generated from Smithy shape ``com.amazonaws.mpa#StartApprovalTeamBaselineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.session_arn


class StartApprovalTeamBaselineResponse(TypedDict, closed=True):
    baseline_session_arn: NotRequired["capo_mpa.types.session_arn.SessionArn"]
    """<p>Amazon Resource Name (ARN) for the session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartApprovalTeamBaselineResponse:
    out: StartApprovalTeamBaselineResponse = {}  # type: ignore[typeddict-item]
    if data.get("BaselineSessionArn") is not None:
        out["baseline_session_arn"] = data["BaselineSessionArn"]
    return out
