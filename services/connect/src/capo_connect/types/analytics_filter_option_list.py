"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsFilterOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_option

AnalyticsFilterOptionList: TypeAlias = list[
    "capo_connect.types.analytics_filter_option.AnalyticsFilterOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsFilterOptionList) -> list:
    import capo_connect.types.analytics_filter_option

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_filter_option._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AnalyticsFilterOptionList:
    import capo_connect.types.analytics_filter_option

    out: AnalyticsFilterOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_filter_option._deserialize_json(item))
    return out
