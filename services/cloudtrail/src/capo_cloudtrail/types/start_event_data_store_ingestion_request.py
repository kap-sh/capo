"""Generated from Smithy shape ``com.amazonaws.cloudtrail#StartEventDataStoreIngestionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.event_data_store_arn


class StartEventDataStoreIngestionRequest(TypedDict, closed=True):
    event_data_store: "capo_cloudtrail.types.event_data_store_arn.EventDataStoreArn"
    """<p>The ARN (or ID suffix of the ARN) of the event data store for which you want to start ingestion.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartEventDataStoreIngestionRequest) -> dict:
    out: dict = {}
    out["EventDataStore"] = value["event_data_store"]
    return out
