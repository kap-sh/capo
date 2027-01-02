"""Generated from Smithy shape ``com.amazonaws.context#StringListPropertyValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.metadata_string_value

StringListPropertyValue: TypeAlias = list[
    "capo_context.types.metadata_string_value.MetadataStringValue"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StringListPropertyValue) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> StringListPropertyValue:
    return [item for item in data if item is not None]
