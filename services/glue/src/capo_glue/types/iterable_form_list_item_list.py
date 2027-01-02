"""Generated from Smithy shape ``com.amazonaws.glue#IterableFormListItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.iterable_form_list_item

IterableFormListItemList: TypeAlias = list[
    "capo_glue.types.iterable_form_list_item.IterableFormListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IterableFormListItemList:
    import capo_glue.types.iterable_form_list_item

    out: IterableFormListItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.iterable_form_list_item._deserialize_aws_json_1_1(item)
        )
    return out
