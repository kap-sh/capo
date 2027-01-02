"""Generated from Smithy shape ``com.amazonaws.applicationsignals#AttributeFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.attribute_filter_value

AttributeFilterValues: TypeAlias = list[
    "capo_application_signals.types.attribute_filter_value.AttributeFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeFilterValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> AttributeFilterValues:
    return [item for item in data if item is not None]
