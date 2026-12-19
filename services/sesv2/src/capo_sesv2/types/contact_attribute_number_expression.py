"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeNumberExpression``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_name
    import capo_sesv2.types.contact_attribute_number_operator
    import capo_sesv2.types.contact_attribute_number_value
    import capo_sesv2.types.contact_attribute_number_values


class ContactAttributeNumberExpression(TypedDict, closed=True):
    attribute_name: "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
    """<p>The name of the attribute.</p>"""
    operator: "capo_sesv2.types.contact_attribute_number_operator.ContactAttributeNumberOperator"
    """<p>The operator to apply. The following are the possible values:</p> <ul> <li> <p> <code>EQUALS</code> – The attribute equals at least one of the <code>Values</code>.</p> </li> <li> <p> <code>NOT_EQUALS</code> – The contact has the attribute, and the attribute equals none of the <code>Values</code>.</p> </li> <li> <p> <code>GREATER_THAN</code>, <code>GREATER_THAN_OR_EQUAL</code>, <code>LESS_THAN</code>, and <code>LESS_THAN_OR_EQUAL</code> – The attribute is greater than, greater than or equal to, less than, or less than or equal to <code>Value</code>, respectively.</p> </li> </ul>"""
    values: NotRequired[
        "capo_sesv2.types.contact_attribute_number_values.ContactAttributeNumberValues"
    ]
    """<p>The values to compare the attribute with, for the <code>EQUALS</code> and <code>NOT_EQUALS</code> operators. You can specify from 1 to 10 values.</p>"""
    value: NotRequired[
        "capo_sesv2.types.contact_attribute_number_value.ContactAttributeNumberValue"
    ]
    """<p>The value to compare the attribute with, for the <code>GREATER_THAN</code>, <code>GREATER_THAN_OR_EQUAL</code>, <code>LESS_THAN</code>, and <code>LESS_THAN_OR_EQUAL</code> operators.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeNumberExpression) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    import capo_sesv2.types.contact_attribute_number_operator

    out["Operator"] = capo_sesv2.types.contact_attribute_number_operator.serialize_json(
        value["operator"]
    )
    if "values" in value:
        import capo_sesv2.types.contact_attribute_number_values

        out["Values"] = capo_sesv2.types.contact_attribute_number_values.serialize_json(
            value["values"]
        )
    if "value" in value:
        out["Value"] = (
            "NaN"
            if value["value"] != value["value"]
            else "Infinity"
            if value["value"] == float("inf")
            else "-Infinity"
            if value["value"] == float("-inf")
            else value["value"]
        )
    return out


def deserialize_json(data: dict) -> ContactAttributeNumberExpression:
    out: ContactAttributeNumberExpression = {}  # type: ignore[typeddict-item]
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    else:
        out["attribute_name"] = ""
    if data.get("Operator") is not None:
        import capo_sesv2.types.contact_attribute_number_operator

        out["operator"] = (
            capo_sesv2.types.contact_attribute_number_operator.deserialize_json(
                data["Operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_sesv2.types.contact_attribute_number_operator.ContactAttributeNumberOperator",
            "",
        )
    if data.get("Values") is not None:
        import capo_sesv2.types.contact_attribute_number_values

        out["values"] = (
            capo_sesv2.types.contact_attribute_number_values.deserialize_json(
                data["Values"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    return out


def redact_sensitive(value: ContactAttributeNumberExpression) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        import capo_sesv2.types.contact_attribute_number_values

        out["values"] = (
            capo_sesv2.types.contact_attribute_number_values.redact_sensitive(
                value["values"]
            )
        )
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
