"""Generated from Smithy shape ``com.amazonaws.glue#TwoInputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.node_id

TwoInputs: TypeAlias = list["capo_glue.types.node_id.NodeId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TwoInputs) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> TwoInputs:
    return [item for item in data if item is not None]
