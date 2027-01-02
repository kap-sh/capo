"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetLookupTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn


class GetLookupTableRequest(TypedDict, closed=True):
    lookup_table_arn: "capo_cloudwatch_logs.types.arn.Arn"
    """<p>The ARN of the lookup table to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetLookupTableRequest) -> dict:
    out: dict = {}
    out["lookupTableArn"] = value["lookup_table_arn"]
    return out
