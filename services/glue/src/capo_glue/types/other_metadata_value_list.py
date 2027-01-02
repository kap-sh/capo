"""Generated from Smithy shape ``com.amazonaws.glue#OtherMetadataValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.other_metadata_value_list_item

OtherMetadataValueList: TypeAlias = list[
    "capo_glue.types.other_metadata_value_list_item.OtherMetadataValueListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OtherMetadataValueList:
    import capo_glue.types.other_metadata_value_list_item

    out: OtherMetadataValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.other_metadata_value_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
