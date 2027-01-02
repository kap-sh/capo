"""Generated from Smithy shape ``com.amazonaws.neptunedata#DeleteStatisticsValueMap``."""

from typing_extensions import NotRequired, TypedDict


class DeleteStatisticsValueMap(TypedDict, closed=True):
    active: NotRequired["bool"]
    """<p>The current status of the statistics.</p>"""
    statistics_id: NotRequired["str"]
    """<p>The ID of the statistics generation run that is currently occurring.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteStatisticsValueMap:
    out: DeleteStatisticsValueMap = {}  # type: ignore[typeddict-item]
    if data.get("active") is not None:
        out["active"] = data["active"]
    if data.get("statisticsId") is not None:
        out["statistics_id"] = data["statisticsId"]
    return out
