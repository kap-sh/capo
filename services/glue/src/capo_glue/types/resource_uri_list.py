"""Generated from Smithy shape ``com.amazonaws.glue#ResourceUriList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.resource_uri

ResourceUriList: TypeAlias = list["capo_glue.types.resource_uri.ResourceUri"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceUriList) -> list:
    import capo_glue.types.resource_uri

    out: list = []
    for item in value:
        out.append(capo_glue.types.resource_uri._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ResourceUriList:
    import capo_glue.types.resource_uri

    out: ResourceUriList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.resource_uri._deserialize_aws_json_1_1(item))
    return out
