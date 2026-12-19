"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeNumberValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_number_value

ContactAttributeNumberValues: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_number_value.ContactAttributeNumberValue"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeNumberValues) -> list:
    return [
        (
            "NaN"
            if item != item
            else "Infinity"
            if item == float("inf")
            else "-Infinity"
            if item == float("-inf")
            else item
        )
        for item in value
    ]


def deserialize_json(data: list) -> ContactAttributeNumberValues:
    return [float(item) for item in data if item is not None]


def redact_sensitive(value: ContactAttributeNumberValues) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
