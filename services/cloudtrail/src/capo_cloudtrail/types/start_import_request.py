"""Generated from Smithy shape ``com.amazonaws.cloudtrail#StartImportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.import_destinations
    import capo_cloudtrail.types.import_source
    import capo_cloudtrail.types.uuid


class StartImportRequest(TypedDict, closed=True):
    destinations: NotRequired[
        "capo_cloudtrail.types.import_destinations.ImportDestinations"
    ]
    """<p> The ARN of the destination event data store. Use this parameter for a new import. </p>"""
    import_source: NotRequired["capo_cloudtrail.types.import_source.ImportSource"]
    """<p> The source S3 bucket for the import. Use this parameter for a new import. </p>"""
    start_event_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> Use with <code>EndEventTime</code> to bound a <code>StartImport</code> request, and limit imported trail events to only those events logged within a specified time period. When you specify a time range, CloudTrail checks the prefix and log file names to verify the names contain a date between the specified <code>StartEventTime</code> and <code>EndEventTime</code> before attempting to import events. </p>"""
    end_event_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> Use with <code>StartEventTime</code> to bound a <code>StartImport</code> request, and limit imported trail events to only those events logged within a specified time period. When you specify a time range, CloudTrail checks the prefix and log file names to verify the names contain a date between the specified <code>StartEventTime</code> and <code>EndEventTime</code> before attempting to import events. </p>"""
    import_id: NotRequired["capo_cloudtrail.types.uuid.UUID"]
    """<p> The ID of the import. Use this parameter when you are retrying an import. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartImportRequest) -> dict:
    out: dict = {}
    if "destinations" in value:
        import capo_cloudtrail.types.import_destinations

        out["Destinations"] = (
            capo_cloudtrail.types.import_destinations._serialize_aws_json_1_1(
                value["destinations"]
            )
        )
    if "import_source" in value:
        import capo_cloudtrail.types.import_source

        out["ImportSource"] = (
            capo_cloudtrail.types.import_source._serialize_aws_json_1_1(
                value["import_source"]
            )
        )
    if "start_event_time" in value:
        import capo_cloudtrail.types.date

        out["StartEventTime"] = capo_cloudtrail.types.date._serialize_aws_json_1_1(
            value["start_event_time"]
        )
    if "end_event_time" in value:
        import capo_cloudtrail.types.date

        out["EndEventTime"] = capo_cloudtrail.types.date._serialize_aws_json_1_1(
            value["end_event_time"]
        )
    if "import_id" in value:
        out["ImportId"] = value["import_id"]
    return out
