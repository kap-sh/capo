"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeBooleanExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_boolean_operator
    import capo_sesv2.types.contact_attribute_name


class ContactAttributeBooleanExpression(TypedDict, closed=True):
    attribute_name: "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
    """<p>The name of the attribute.</p>"""
    operator: "capo_sesv2.types.contact_attribute_boolean_operator.ContactAttributeBooleanOperator"
    """<p>The operator to apply. <code>IS_TRUE</code> matches contacts whose attribute is true. <code>IS_FALSE</code> matches contacts that have the attribute and whose attribute is false.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeBooleanExpression) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    import capo_sesv2.types.contact_attribute_boolean_operator

    out["Operator"] = (
        capo_sesv2.types.contact_attribute_boolean_operator.serialize_json(
            value["operator"]
        )
    )
    return out


def deserialize_json(data: dict) -> ContactAttributeBooleanExpression:
    out: ContactAttributeBooleanExpression = {}  # type: ignore[typeddict-item]
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    else:
        out["attribute_name"] = ""
    if data.get("Operator") is not None:
        import capo_sesv2.types.contact_attribute_boolean_operator

        out["operator"] = (
            capo_sesv2.types.contact_attribute_boolean_operator.deserialize_json(
                data["Operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_sesv2.types.contact_attribute_boolean_operator.ContactAttributeBooleanOperator",
            "",
        )
    return out
