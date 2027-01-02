"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeTableOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.table_description


class DescribeTableOutput(TypedDict, closed=True):
    table: NotRequired["capo_dynamodb.types.table_description.TableDescription"]
    """<p>The properties of the table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeTableOutput:
    out: DescribeTableOutput = {}  # type: ignore[typeddict-item]
    if data.get("Table") is not None:
        import capo_dynamodb.types.table_description

        out["table"] = capo_dynamodb.types.table_description._deserialize_aws_json_1_0(
            data["Table"]
        )
    return out
