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
def _serialize_json(value: ContactAttributeExistenceExpression) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    import capo_sesv2.types.contact_attribute_existence_operator

    out["Operator"] = (
        capo_sesv2.types.contact_attribute_existence_operator._serialize_json(
            value["operator"]
        )
    )
    return out
