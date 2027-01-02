"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ScheduledQueryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.scheduled_query

ScheduledQueryList: TypeAlias = list[
    "capo_timestream_query.types.scheduled_query.ScheduledQuery"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ScheduledQueryList:
    import capo_timestream_query.types.scheduled_query

    out: ScheduledQueryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_query.types.scheduled_query._deserialize_aws_json_1_0(item)
        )
    return out
