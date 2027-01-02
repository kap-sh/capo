"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetFailureModeFindingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.finding


class GetFailureModeFindingResponse(TypedDict, closed=True):
    finding: NotRequired["capo_resiliencehubv2.types.finding.Finding"]
    """<p>The requested finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFailureModeFindingResponse:
    out: GetFailureModeFindingResponse = {}  # type: ignore[typeddict-item]
    if data.get("finding") is not None:
        import capo_resiliencehubv2.types.finding

        out["finding"] = capo_resiliencehubv2.types.finding._deserialize_json(
            data["finding"]
        )
    return out
