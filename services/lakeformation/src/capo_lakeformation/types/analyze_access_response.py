"""Generated from Smithy shape ``com.amazonaws.lakeformation#AnalyzeAccessResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.access_decision


class AnalyzeAccessResponse(TypedDict, closed=True):
    access_decision: NotRequired[
        "capo_lakeformation.types.access_decision.AccessDecision"
    ]
    """<p>The principal's access on the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyzeAccessResponse:
    out: AnalyzeAccessResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessDecision") is not None:
        import capo_lakeformation.types.access_decision

        out["access_decision"] = (
            capo_lakeformation.types.access_decision._deserialize_json(
                data["AccessDecision"]
            )
        )
    return out
