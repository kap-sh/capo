"""Generated from Smithy shape ``com.amazonaws.xray#GetTraceGraphResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.service_list
    import capo_xray.types.string


class GetTraceGraphResult(TypedDict, closed=True):
    services: NotRequired["capo_xray.types.service_list.ServiceList"]
    """<p>The services that have processed one of the specified requests.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTraceGraphResult:
    out: GetTraceGraphResult = {}  # type: ignore[typeddict-item]
    if data.get("Services") is not None:
        import capo_xray.types.service_list

        out["services"] = capo_xray.types.service_list._deserialize_json(
            data["Services"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
