"""Generated from Smithy shape ``com.amazonaws.textract#FallbackBlueprintItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.blueprint_item

FallbackBlueprintItems: TypeAlias = list[
    "capo_textract.types.blueprint_item.BlueprintItem"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FallbackBlueprintItems) -> list:
    import capo_textract.types.blueprint_item

    out: list = []
    for item in value:
        out.append(capo_textract.types.blueprint_item._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> FallbackBlueprintItems:
    import capo_textract.types.blueprint_item

    out: FallbackBlueprintItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_item._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FallbackBlueprintItems) -> list:
    import capo_textract.types.blueprint_item

    out: list = []
    for item in value:
        out.append(capo_textract.types.blueprint_item._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> FallbackBlueprintItems:
    import capo_textract.types.blueprint_item

    out: FallbackBlueprintItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_item._deserialize_cbor(item))
    return out
