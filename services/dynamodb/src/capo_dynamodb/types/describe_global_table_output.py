"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeGlobalTableOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.global_table_description


class DescribeGlobalTableOutput(TypedDict, closed=True):
    global_table_description: NotRequired[
        "capo_dynamodb.types.global_table_description.GlobalTableDescription"
    ]
    """<p>Contains the details of the global table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeGlobalTableOutput:
    out: DescribeGlobalTableOutput = {}  # type: ignore[typeddict-item]
    if data.get("GlobalTableDescription") is not None:
        import capo_dynamodb.types.global_table_description

        out["global_table_description"] = (
            capo_dynamodb.types.global_table_description._deserialize_aws_json_1_0(
                data["GlobalTableDescription"]
            )
        )
    return out
