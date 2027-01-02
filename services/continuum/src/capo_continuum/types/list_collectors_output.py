"""Generated from Smithy shape ``com.amazonaws.continuum#ListCollectorsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.collector_summaries


class ListCollectorsOutput(TypedDict, closed=True):
    items: "capo_continuum.types.collector_summaries.CollectorSummaries"
    """<p>The items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCollectorsOutput:
    out: ListCollectorsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_continuum.types.collector_summaries

        out["items"] = capo_continuum.types.collector_summaries._deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    return out
