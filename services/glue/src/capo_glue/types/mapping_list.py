"""Generated from Smithy shape ``com.amazonaws.glue#MappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.mapping_entry

MappingList: TypeAlias = list["capo_glue.types.mapping_entry.MappingEntry"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MappingList) -> list:
    import capo_glue.types.mapping_entry

    out: list = []
    for item in value:
        out.append(capo_glue.types.mapping_entry._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> MappingList:
    import capo_glue.types.mapping_entry

    out: MappingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.mapping_entry._deserialize_aws_json_1_1(item))
    return out
