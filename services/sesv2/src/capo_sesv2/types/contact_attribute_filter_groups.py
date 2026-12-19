"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeFilterGroups``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_filter_group

ContactAttributeFilterGroups: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_filter_group.ContactAttributeFilterGroup"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeFilterGroups) -> list:
    import capo_sesv2.types.contact_attribute_filter_group

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.contact_attribute_filter_group.serialize_json(item))
    return out


def deserialize_json(data: list) -> ContactAttributeFilterGroups:
    import capo_sesv2.types.contact_attribute_filter_group

    out: ContactAttributeFilterGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sesv2.types.contact_attribute_filter_group.deserialize_json(item)
        )
    return out


def redact_sensitive(value: ContactAttributeFilterGroups) -> list[Any]:
    import capo_sesv2.types.contact_attribute_filter_group

    return [
        capo_sesv2.types.contact_attribute_filter_group.redact_sensitive(item)
        for item in value
    ]
