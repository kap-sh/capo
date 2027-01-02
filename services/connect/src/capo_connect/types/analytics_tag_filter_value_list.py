"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsTagFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_tag_filter_value

AnalyticsTagFilterValueList: TypeAlias = list[
    "capo_connect.types.analytics_tag_filter_value.AnalyticsTagFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsTagFilterValueList) -> list:
    import capo_connect.types.analytics_tag_filter_value

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_tag_filter_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AnalyticsTagFilterValueList:
    import capo_connect.types.analytics_tag_filter_value

    out: AnalyticsTagFilterValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_tag_filter_value._deserialize_json(item)
        )
    return out
