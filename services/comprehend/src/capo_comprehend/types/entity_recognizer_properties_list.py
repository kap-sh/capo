"""Generated from Smithy shape ``com.amazonaws.comprehend#EntityRecognizerPropertiesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.entity_recognizer_properties

EntityRecognizerPropertiesList: TypeAlias = list[
    "capo_comprehend.types.entity_recognizer_properties.EntityRecognizerProperties"
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: list) -> EntityRecognizerPropertiesList:
    import capo_comprehend.types.entity_recognizer_properties

    out: EntityRecognizerPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.entity_recognizer_properties.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> EntityRecognizerPropertiesList:
    import capo_comprehend.types.entity_recognizer_properties

    out: EntityRecognizerPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.entity_recognizer_properties.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: EntityRecognizerPropertiesList) -> list[Any]:
    import capo_comprehend.types.entity_recognizer_properties

    return [
        capo_comprehend.types.entity_recognizer_properties.redact_sensitive(item)
        for item in value
    ]
