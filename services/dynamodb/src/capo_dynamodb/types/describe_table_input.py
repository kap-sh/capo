"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.table_arn


class DescribeTableInput(TypedDict, closed=True):
    table_name: "capo_dynamodb.types.table_arn.TableArn"
    """<p>The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this parameter.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeTableInput) -> dict:
    out: dict = {}
    out["TableName"] = value["table_name"]
    return out
