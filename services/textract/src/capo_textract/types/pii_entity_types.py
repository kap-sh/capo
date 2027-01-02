"""Generated from Smithy shape ``com.amazonaws.textract#PIIEntityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.pii_entity_type

PIIEntityTypes: TypeAlias = list["capo_textract.types.pii_entity_type.PIIEntityType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PIIEntityTypes) -> list:
    import capo_textract.types.pii_entity_type

    out: list = []
    for item in value:
        out.append(capo_textract.types.pii_entity_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> PIIEntityTypes:
    import capo_textract.types.pii_entity_type

    out: PIIEntityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.pii_entity_type._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PIIEntityTypes) -> list:
    import capo_textract.types.pii_entity_type

    out: list = []
    for item in value:
        out.append(capo_textract.types.pii_entity_type._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> PIIEntityTypes:
    import capo_textract.types.pii_entity_type

    out: PIIEntityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.pii_entity_type._deserialize_cbor(item))
    return out
