"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfPiiEntityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.pii_entity_type

ListOfPiiEntityTypes: TypeAlias = list[
    "capo_comprehend.types.pii_entity_type.PiiEntityType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOfPiiEntityTypes) -> list:
    import capo_comprehend.types.pii_entity_type

    out: list = []
    for item in value:
        out.append(capo_comprehend.types.pii_entity_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ListOfPiiEntityTypes:
    import capo_comprehend.types.pii_entity_type

    out: ListOfPiiEntityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.pii_entity_type._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOfPiiEntityTypes) -> list:
    import capo_comprehend.types.pii_entity_type

    out: list = []
    for item in value:
        out.append(capo_comprehend.types.pii_entity_type._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ListOfPiiEntityTypes:
    import capo_comprehend.types.pii_entity_type

    out: ListOfPiiEntityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.pii_entity_type._deserialize_cbor(item))
    return out
