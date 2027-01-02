"""Generated from Smithy shape ``com.amazonaws.comprehend#EntityRecognizerMetadataEntityTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.entity_recognizer_metadata_entity_types_list_item

EntityRecognizerMetadataEntityTypesList: TypeAlias = list[
    "capo_comprehend.types.entity_recognizer_metadata_entity_types_list_item.EntityRecognizerMetadataEntityTypesListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntityRecognizerMetadataEntityTypesList:
    import capo_comprehend.types.entity_recognizer_metadata_entity_types_list_item

    out: EntityRecognizerMetadataEntityTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.entity_recognizer_metadata_entity_types_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntityRecognizerMetadataEntityTypesList:
    import capo_comprehend.types.entity_recognizer_metadata_entity_types_list_item

    out: EntityRecognizerMetadataEntityTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.entity_recognizer_metadata_entity_types_list_item._deserialize_cbor(
                item
            )
        )
    return out
