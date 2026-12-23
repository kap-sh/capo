"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDataSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_data_segment

AnalyticsDataSegmentList: TypeAlias = list[
    "capo_connect.types.analytics_data_segment.AnalyticsDataSegment"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDataSegmentList) -> list:
    import capo_connect.types.analytics_data_segment

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_data_segment.serialize_json(item))
    return out


def deserialize_json(data: list) -> AnalyticsDataSegmentList:
    import capo_connect.types.analytics_data_segment

    out: AnalyticsDataSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_data_segment.deserialize_json(item))
    return out
