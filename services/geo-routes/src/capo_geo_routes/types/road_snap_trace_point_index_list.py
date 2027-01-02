"""Generated from Smithy shape ``com.amazonaws.georoutes#RoadSnapTracePointIndexList``."""

from typing import TypeAlias

RoadSnapTracePointIndexList: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoadSnapTracePointIndexList:
    return [item for item in data if item is not None]
