"""Generated from Smithy shape ``com.amazonaws.cloudtrail#GetImportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.import_destinations
    import capo_cloudtrail.types.import_source
    import capo_cloudtrail.types.import_statistics
    import capo_cloudtrail.types.import_status
    import capo_cloudtrail.types.uuid


class GetImportResponse(TypedDict, closed=True):
    import_id: NotRequired["capo_cloudtrail.types.uuid.UUID"]
    """<p> The ID of the import. </p>"""
    destinations: NotRequired[
        "capo_cloudtrail.types.import_destinations.ImportDestinations"
    ]
    """<p> The ARN of the destination event data store. </p>"""
    import_source: NotRequired["capo_cloudtrail.types.import_source.ImportSource"]
    """<p> The source S3 bucket. </p>"""
    start_event_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> Used with <code>EndEventTime</code> to bound a <code>StartImport</code> request, and limit imported trail events to only those events logged within a specified time period. </p>"""
    end_event_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> Used with <code>StartEventTime</code> to bound a <code>StartImport</code> request, and limit imported trail events to only those events logged within a specified time period. </p>"""
    import_status: NotRequired["capo_cloudtrail.types.import_status.ImportStatus"]
    """<p> The status of the import. </p>"""
    created_timestamp: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> The timestamp of the import's creation. </p>"""
    updated_timestamp: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> The timestamp of when the import was updated. </p>"""
    import_statistics: NotRequired[
        "capo_cloudtrail.types.import_statistics.ImportStatistics"
    ]
    """<p> Provides statistics for the import. CloudTrail does not update import statistics in real-time. Returned values for parameters such as <code>EventsCompleted</code> may be lower than the actual value, because CloudTrail updates statistics incrementally over the course of the import. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetImportResponse:
    out: GetImportResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImportId") is not None:
        out["import_id"] = data["ImportId"]
    if data.get("Destinations") is not None:
        import capo_cloudtrail.types.import_destinations

        out["destinations"] = (
            capo_cloudtrail.types.import_destinations._deserialize_aws_json_1_1(
                data["Destinations"]
            )
        )
    if data.get("ImportSource") is not None:
        import capo_cloudtrail.types.import_source

        out["import_source"] = (
            capo_cloudtrail.types.import_source._deserialize_aws_json_1_1(
                data["ImportSource"]
            )
        )
    if data.get("StartEventTime") is not None:
        import capo_cloudtrail.types.date

        out["start_event_time"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["StartEventTime"]
        )
    if data.get("EndEventTime") is not None:
        import capo_cloudtrail.types.date

        out["end_event_time"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["EndEventTime"]
        )
    if data.get("ImportStatus") is not None:
        import capo_cloudtrail.types.import_status

        out["import_status"] = (
            capo_cloudtrail.types.import_status._deserialize_aws_json_1_1(
                data["ImportStatus"]
            )
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_cloudtrail.types.date

        out["created_timestamp"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["CreatedTimestamp"]
        )
    if data.get("UpdatedTimestamp") is not None:
        import capo_cloudtrail.types.date

        out["updated_timestamp"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["UpdatedTimestamp"]
        )
    if data.get("ImportStatistics") is not None:
        import capo_cloudtrail.types.import_statistics

        out["import_statistics"] = (
            capo_cloudtrail.types.import_statistics._deserialize_aws_json_1_1(
                data["ImportStatistics"]
            )
        )
    return out
