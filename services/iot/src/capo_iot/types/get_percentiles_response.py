"""Generated from Smithy shape ``com.amazonaws.iot#GetPercentilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.percentiles


class GetPercentilesResponse(TypedDict, closed=True):
    percentiles: NotRequired["capo_iot.types.percentiles.Percentiles"]
    """<p>The percentile values of the aggregated fields.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPercentilesResponse:
    out: GetPercentilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("percentiles") is not None:
        import capo_iot.types.percentiles

        out["percentiles"] = capo_iot.types.percentiles._deserialize_json(
            data["percentiles"]
        )
    return out
