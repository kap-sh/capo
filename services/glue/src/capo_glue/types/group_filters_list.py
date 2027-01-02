"""Generated from Smithy shape ``com.amazonaws.glue#GroupFiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.group_filters

GroupFiltersList: TypeAlias = list["capo_glue.types.group_filters.GroupFilters"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroupFiltersList) -> list:
    import capo_glue.types.group_filters

    out: list = []
    for item in value:
        out.append(capo_glue.types.group_filters._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> GroupFiltersList:
    import capo_glue.types.group_filters

    out: GroupFiltersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.group_filters._deserialize_aws_json_1_1(item))
    return out
