"""Generated from Smithy shape ``com.amazonaws.timestreamquery#TimestreamDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.resource_name


class TimestreamDestination(TypedDict, closed=True):
    database_name: NotRequired["capo_timestream_query.types.resource_name.ResourceName"]
    """<p>Timestream database name. </p>"""
    table_name: NotRequired["capo_timestream_query.types.resource_name.ResourceName"]
    """<p>Timestream table name. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> TimestreamDestination:
    out: TimestreamDestination = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    return out
