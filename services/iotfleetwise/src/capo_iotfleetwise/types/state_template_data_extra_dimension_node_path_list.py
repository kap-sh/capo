"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#StateTemplateDataExtraDimensionNodePathList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.node_path

StateTemplateDataExtraDimensionNodePathList: TypeAlias = list[
    "capo_iotfleetwise.types.node_path.NodePath"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StateTemplateDataExtraDimensionNodePathList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(
    data: list,
) -> StateTemplateDataExtraDimensionNodePathList:
    return [item for item in data if item is not None]
