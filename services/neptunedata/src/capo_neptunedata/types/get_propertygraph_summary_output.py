"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetPropertygraphSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.propertygraph_summary_value_map


class GetPropertygraphSummaryOutput(TypedDict, closed=True):
    status_code: NotRequired["int"]
    """<p>The HTTP return code of the request. If the request succeeded, the code is 200.</p>"""
    payload: NotRequired[
        "capo_neptunedata.types.propertygraph_summary_value_map.PropertygraphSummaryValueMap"
    ]
    """<p>Payload containing the property graph summary response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPropertygraphSummaryOutput:
    out: GetPropertygraphSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("payload") is not None:
        import capo_neptunedata.types.propertygraph_summary_value_map

        out["payload"] = (
            capo_neptunedata.types.propertygraph_summary_value_map._deserialize_json(
                data["payload"]
            )
        )
    return out
