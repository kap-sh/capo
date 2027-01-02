"""Generated from Smithy shape ``com.amazonaws.glue#ItemErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.item_error

ItemErrorList: TypeAlias = list["capo_glue.types.item_error.ItemError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ItemErrorList:
    import capo_glue.types.item_error

    out: ItemErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.item_error._deserialize_aws_json_1_1(item))
    return out
