"""Generated from Smithy shape ``com.amazonaws.context#FilterStringListValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.entity_filter_value

FilterStringListValue: TypeAlias = list[
    "capo_context.types.entity_filter_value.EntityFilterValue"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FilterStringListValue) -> list:
    return list(value)


def deserialize_cbor(data: list) -> FilterStringListValue:
    return [item for item in data if item is not None]
