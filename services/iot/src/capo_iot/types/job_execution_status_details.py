"""Generated from Smithy shape ``com.amazonaws.iot#JobExecutionStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.details_map


class JobExecutionStatusDetails(TypedDict, closed=True):
    details_map: NotRequired["capo_iot.types.details_map.DetailsMap"]
    """<p>The job execution status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobExecutionStatusDetails:
    out: JobExecutionStatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("detailsMap") is not None:
        import capo_iot.types.details_map

        out["details_map"] = capo_iot.types.details_map._deserialize_json(
            data["detailsMap"]
        )
    return out
