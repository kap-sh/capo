"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#QueryDataPointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.query_data_point

QueryDataPointList: TypeAlias = list[
    "capo_resiliencehubv2.types.query_data_point.QueryDataPoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryDataPointList:
    import capo_resiliencehubv2.types.query_data_point

    out: QueryDataPointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.query_data_point._deserialize_json(item))
    return out
