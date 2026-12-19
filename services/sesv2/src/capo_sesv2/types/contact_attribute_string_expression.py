"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeStringExpression``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_name
    import capo_sesv2.types.contact_attribute_string_operator
    import capo_sesv2.types.contact_attribute_string_values


class ContactAttributeStringExpression(TypedDict, closed=True):
    attribute_name: "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
    """<p>The name of the attribute.</p>"""
    operator: "capo_sesv2.types.contact_attribute_string_operator.ContactAttributeStringOperator"
    """<p>The operator to apply. The following are the possible values:</p> <ul> <li> <p> <code>EQUALS</code> – The attribute equals at least one of the values.</p> </li> <li> <p> <code>NOT_EQUALS</code> – The contact has the attribute, and the attribute equals none of the values.</p> </li> <li> <p> <code>CONTAINS</code> – The attribute contains at least one of the values. Each value must have at least 3 characters, or Amazon SES API v2 rejects the request with a <code>BadRequestException</code>.</p> </li> <li> <p> <code>NOT_CONTAINS</code> – The contact has the attribute, and the attribute contains none of the values.</p> </li> </ul>"""
    values: (
        "capo_sesv2.types.contact_attribute_string_values.ContactAttributeStringValues"
    )
    """<p>The values to compare the attribute with. You can specify from 1 to 10 values, and each value can have from 1 to 256 characters.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeStringExpression) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    import capo_sesv2.types.contact_attribute_string_operator

    out["Operator"] = capo_sesv2.types.contact_attribute_string_operator.serialize_json(
        value["operator"]
    )
    import capo_sesv2.types.contact_attribute_string_values

    out["Values"] = capo_sesv2.types.contact_attribute_string_values.serialize_json(
        value["values"]
    )
    return out


def deserialize_json(data: dict) -> ContactAttributeStringExpression:
    out: ContactAttributeStringExpression = {}  # type: ignore[typeddict-item]
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    else:
        out["attribute_name"] = ""
    if data.get("Operator") is not None:
        import capo_sesv2.types.contact_attribute_string_operator

        out["operator"] = (
            capo_sesv2.types.contact_attribute_string_operator.deserialize_json(
                data["Operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_sesv2.types.contact_attribute_string_operator.ContactAttributeStringOperator",
            "",
        )
    if data.get("Values") is not None:
        import capo_sesv2.types.contact_attribute_string_values

        out["values"] = (
            capo_sesv2.types.contact_attribute_string_values.deserialize_json(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    return out


def redact_sensitive(value: ContactAttributeStringExpression) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        import capo_sesv2.types.contact_attribute_string_values

        out["values"] = (
            capo_sesv2.types.contact_attribute_string_values.redact_sensitive(
                value["values"]
            )
        )
    return out
