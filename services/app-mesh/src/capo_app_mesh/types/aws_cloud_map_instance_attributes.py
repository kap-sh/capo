"""Generated from Smithy shape ``com.amazonaws.appmesh#AwsCloudMapInstanceAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.aws_cloud_map_instance_attribute

AwsCloudMapInstanceAttributes: TypeAlias = list[
    "capo_app_mesh.types.aws_cloud_map_instance_attribute.AwsCloudMapInstanceAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudMapInstanceAttributes) -> list:
    import capo_app_mesh.types.aws_cloud_map_instance_attribute

    out: list = []
    for item in value:
        out.append(
            capo_app_mesh.types.aws_cloud_map_instance_attribute._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsCloudMapInstanceAttributes:
    import capo_app_mesh.types.aws_cloud_map_instance_attribute

    out: AwsCloudMapInstanceAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_app_mesh.types.aws_cloud_map_instance_attribute._deserialize_json(item)
        )
    return out
