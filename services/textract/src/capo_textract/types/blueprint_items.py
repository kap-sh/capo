"""Generated from Smithy shape ``com.amazonaws.textract#BlueprintItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.blueprint_item

BlueprintItems: TypeAlias = list["capo_textract.types.blueprint_item.BlueprintItem"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BlueprintItems) -> list:
    import capo_textract.types.blueprint_item

    out: list = []
    for item in value:
        out.append(capo_textract.types.blueprint_item._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> BlueprintItems:
    import capo_textract.types.blueprint_item

    out: BlueprintItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_item._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BlueprintItems) -> list:
    import capo_textract.types.blueprint_item

    out: list = []
    for item in value:
        out.append(capo_textract.types.blueprint_item._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> BlueprintItems:
    import capo_textract.types.blueprint_item

    out: BlueprintItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_item._deserialize_cbor(item))
    return out
