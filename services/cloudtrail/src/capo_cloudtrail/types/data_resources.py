"""Generated from Smithy shape ``com.amazonaws.cloudtrail#DataResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.data_resource

DataResources: TypeAlias = list["capo_cloudtrail.types.data_resource.DataResource"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataResources) -> list:
    import capo_cloudtrail.types.data_resource

    out: list = []
    for item in value:
        out.append(capo_cloudtrail.types.data_resource._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DataResources:
    import capo_cloudtrail.types.data_resource

    out: DataResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.data_resource._deserialize_aws_json_1_1(item))
    return out
