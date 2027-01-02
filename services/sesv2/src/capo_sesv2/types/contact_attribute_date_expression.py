"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeDateExpression``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_date_operator
    import capo_sesv2.types.contact_attribute_date_value
    import capo_sesv2.types.contact_attribute_name


class ContactAttributeDateExpression(TypedDict, closed=True):
    attribute_name: "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
    """<p>The name of the attribute.</p>"""
    operator: (
        "capo_sesv2.types.contact_attribute_date_operator.ContactAttributeDateOperator"
    )
    """<p>The operator to apply. <code>BEFORE</code> matches contacts whose attribute is before <code>Value</code>. <code>AFTER</code> matches contacts whose attribute is after <code>Value</code>.</p>"""
    value: "capo_sesv2.types.contact_attribute_date_value.ContactAttributeDateValue"
    """<p>The timestamp to compare the attribute with.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeDateExpression) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    import capo_sesv2.types.contact_attribute_date_operator

    out["Operator"] = capo_sesv2.types.contact_attribute_date_operator._serialize_json(
        value["operator"]
    )
    import capo_sesv2.types.contact_attribute_date_value

    out["Value"] = capo_sesv2.types.contact_attribute_date_value._serialize_json(
        value["value"]
    )
    return out


def _redact_sensitive(value: ContactAttributeDateExpression) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
