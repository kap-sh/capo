"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfWarnings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.warnings_list_item

ListOfWarnings: TypeAlias = list[
    "capo_comprehend.types.warnings_list_item.WarningsListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfWarnings:
    import capo_comprehend.types.warnings_list_item

    out: ListOfWarnings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.warnings_list_item._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfWarnings:
    import capo_comprehend.types.warnings_list_item

    out: ListOfWarnings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.warnings_list_item._deserialize_cbor(item))
    return out
