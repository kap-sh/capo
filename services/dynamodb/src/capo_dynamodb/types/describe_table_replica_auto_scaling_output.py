"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeTableReplicaAutoScalingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.table_auto_scaling_description


class DescribeTableReplicaAutoScalingOutput(TypedDict, closed=True):
    table_auto_scaling_description: NotRequired[
        "capo_dynamodb.types.table_auto_scaling_description.TableAutoScalingDescription"
    ]
    """<p>Represents the auto scaling properties of the table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeTableReplicaAutoScalingOutput:
    out: DescribeTableReplicaAutoScalingOutput = {}  # type: ignore[typeddict-item]
    if data.get("TableAutoScalingDescription") is not None:
        import capo_dynamodb.types.table_auto_scaling_description

        out["table_auto_scaling_description"] = (
            capo_dynamodb.types.table_auto_scaling_description._deserialize_aws_json_1_0(
                data["TableAutoScalingDescription"]
            )
        )
    return out
