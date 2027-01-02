"""Generated from Smithy shape ``com.amazonaws.timestreamquery#UpdateScheduledQueryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.amazon_resource_name
    import capo_timestream_query.types.scheduled_query_state


class UpdateScheduledQueryRequest(TypedDict, closed=True):
    scheduled_query_arn: (
        "capo_timestream_query.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>ARN of the scheuled query.</p>"""
    state: "capo_timestream_query.types.scheduled_query_state.ScheduledQueryState"
    """<p>State of the scheduled query. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateScheduledQueryRequest) -> dict:
    out: dict = {}
    out["ScheduledQueryArn"] = value["scheduled_query_arn"]
    import capo_timestream_query.types.scheduled_query_state

    out["State"] = (
        capo_timestream_query.types.scheduled_query_state._serialize_aws_json_1_0(
            value["state"]
        )
    )
    return out
