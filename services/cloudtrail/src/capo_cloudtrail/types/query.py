"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Query``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.query_status
    import capo_cloudtrail.types.uuid


class Query(TypedDict, closed=True):
    query_id: NotRequired["capo_cloudtrail.types.uuid.UUID"]
    """<p>The ID of a query.</p>"""
    query_status: NotRequired["capo_cloudtrail.types.query_status.QueryStatus"]
    """<p>The status of the query. This can be <code>QUEUED</code>, <code>RUNNING</code>, <code>FINISHED</code>, <code>FAILED</code>, <code>TIMED_OUT</code>, or <code>CANCELLED</code>.</p>"""
    creation_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p>The creation time of a query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Query:
    out: Query = {}  # type: ignore[typeddict-item]
    if data.get("QueryId") is not None:
        out["query_id"] = data["QueryId"]
    if data.get("QueryStatus") is not None:
        import capo_cloudtrail.types.query_status

        out["query_status"] = (
            capo_cloudtrail.types.query_status._deserialize_aws_json_1_1(
                data["QueryStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_cloudtrail.types.date

        out["creation_time"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
