"""Generated from Smithy shape ``com.amazonaws.neptunedata#RefreshStatisticsIdMap``."""

from typing_extensions import NotRequired, TypedDict


class RefreshStatisticsIdMap(TypedDict, closed=True):
    statistics_id: NotRequired["str"]
    """<p>The ID of the statistics generation run that is currently occurring.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RefreshStatisticsIdMap:
    out: RefreshStatisticsIdMap = {}  # type: ignore[typeddict-item]
    if data.get("statisticsId") is not None:
        out["statistics_id"] = data["statisticsId"]
    return out
