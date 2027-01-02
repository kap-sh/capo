"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfExtractedCharacters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.extracted_characters_list_item

ListOfExtractedCharacters: TypeAlias = list[
    "capo_comprehend.types.extracted_characters_list_item.ExtractedCharactersListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfExtractedCharacters:
    import capo_comprehend.types.extracted_characters_list_item

    out: ListOfExtractedCharacters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.extracted_characters_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfExtractedCharacters:
    import capo_comprehend.types.extracted_characters_list_item

    out: ListOfExtractedCharacters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.extracted_characters_list_item._deserialize_cbor(item)
        )
    return out
