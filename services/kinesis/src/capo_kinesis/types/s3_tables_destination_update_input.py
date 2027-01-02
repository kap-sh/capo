"""Generated from Smithy shape ``com.amazonaws.kinesis#S3TablesDestinationUpdateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.data_freshness_in_seconds


class S3TablesDestinationUpdateInput(TypedDict, closed=True):
    data_freshness_in_seconds: (
        "capo_kinesis.types.data_freshness_in_seconds.DataFreshnessInSeconds"
    )
    """<p>The maximum age, in seconds, of undelivered data before the channel delivers it to the destination.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3TablesDestinationUpdateInput) -> dict:
    out: dict = {}
    out["DataFreshnessInSeconds"] = value["data_freshness_in_seconds"]
    return out
