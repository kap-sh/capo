"""Generated from Smithy shape ``com.amazonaws.continuum#GetPackageDecisionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.decision_id


class GetPackageDecisionRequest(TypedDict, closed=True):
    decision_id: "capo_continuum.types.decision_id.DecisionId"
    """<p>The ID of the decision, as returned by CreatePackageDecision.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPackageDecisionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPackageDecisionRequest:
    out: GetPackageDecisionRequest = {}  # type: ignore[typeddict-item]
    if data.get("decisionId") is not None:
        out["decision_id"] = data["decisionId"]
    else:
        out["decision_id"] = ""
    return out
