"""Generated from Smithy shape ``com.amazonaws.context#FilterStringListValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.entity_filter_value

FilterStringListValue: TypeAlias = list[
    "capo_context.types.entity_filter_value.EntityFilterValue"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterStringListValue) -> list:
    return list(value)
