"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeExpressions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_expression

ContactAttributeExpressions: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_expression.ContactAttributeExpression"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeExpressions) -> list:
    import capo_sesv2.types.contact_attribute_expression

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.contact_attribute_expression.serialize_json(item))
    return out


def deserialize_json(data: list) -> ContactAttributeExpressions:
    import capo_sesv2.types.contact_attribute_expression

    out: ContactAttributeExpressions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.contact_attribute_expression.deserialize_json(item))
    return out


def redact_sensitive(value: ContactAttributeExpressions) -> list[Any]:
    import capo_sesv2.types.contact_attribute_expression

    return [
        capo_sesv2.types.contact_attribute_expression.redact_sensitive(item)
        for item in value
    ]
