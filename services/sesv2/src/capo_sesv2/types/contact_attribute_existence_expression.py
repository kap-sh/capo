"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeExistenceExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_existence_operator
    import capo_sesv2.types.contact_attribute_name


class ContactAttributeExistenceExpression(TypedDict, closed=True):
    attribute_name: "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
    """<p>The name of the attribute.</p>"""
    operator: "capo_sesv2.types.contact_attribute_existence_operator.ContactAttributeExistenceOperator"
    """<p>The operator to apply. <code>EXISTS</code> matches contacts that have the attribute. <code>NOT_EXISTS</code> matches contacts that don't have the attribute.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeExistenceExpression) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    import capo_sesv2.types.contact_attribute_existence_operator

    out["Operator"] = (
        capo_sesv2.types.contact_attribute_existence_operator.serialize_json(
            value["operator"]
        )
    )
    return out


def deserialize_json(data: dict) -> ContactAttributeExistenceExpression:
    out: ContactAttributeExistenceExpression = {}  # type: ignore[typeddict-item]
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    else:
        out["attribute_name"] = ""
    if data.get("Operator") is not None:
        import capo_sesv2.types.contact_attribute_existence_operator

        out["operator"] = (
            capo_sesv2.types.contact_attribute_existence_operator.deserialize_json(
                data["Operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_sesv2.types.contact_attribute_existence_operator.ContactAttributeExistenceOperator",
            "",
        )
    return out
