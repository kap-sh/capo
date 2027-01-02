"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ImportsListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.import_destinations
    import capo_cloudtrail.types.import_status
    import capo_cloudtrail.types.uuid


class ImportsListItem(TypedDict, closed=True):
    import_id: NotRequired["capo_cloudtrail.types.uuid.UUID"]
    """<p> The ID of the import. </p>"""
    import_status: NotRequired["capo_cloudtrail.types.import_status.ImportStatus"]
    """<p> The status of the import. </p>"""
    destinations: NotRequired[
        "capo_cloudtrail.types.import_destinations.ImportDestinations"
    ]
    """<p> The ARN of the destination event data store. </p>"""
    created_timestamp: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> The timestamp of the import's creation. </p>"""
    updated_timestamp: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p> The timestamp of the import's last update. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImportsListItem:
    out: ImportsListItem = {}  # type: ignore[typeddict-item]
    if data.get("ImportId") is not None:
        out["import_id"] = data["ImportId"]
    if data.get("ImportStatus") is not None:
        import capo_cloudtrail.types.import_status

        out["import_status"] = (
            capo_cloudtrail.types.import_status._deserialize_aws_json_1_1(
                data["ImportStatus"]
            )
        )
    if data.get("Destinations") is not None:
        import capo_cloudtrail.types.import_destinations

        out["destinations"] = (
            capo_cloudtrail.types.import_destinations._deserialize_aws_json_1_1(
                data["Destinations"]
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
    return out
