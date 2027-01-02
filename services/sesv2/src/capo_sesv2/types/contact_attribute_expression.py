"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeExpression``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_sesv2.errors import SerializationError
from capo_sesv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_boolean_expression
    import capo_sesv2.types.contact_attribute_date_expression
    import capo_sesv2.types.contact_attribute_existence_expression
    import capo_sesv2.types.contact_attribute_number_expression
    import capo_sesv2.types.contact_attribute_string_expression


class ContactAttributeExpressionStringExpressionMember(TypedDict, closed=True):
    StringExpression: "capo_sesv2.types.contact_attribute_string_expression.ContactAttributeStringExpression"


class ContactAttributeExpressionNumberExpressionMember(TypedDict, closed=True):
    NumberExpression: "capo_sesv2.types.contact_attribute_number_expression.ContactAttributeNumberExpression"


class ContactAttributeExpressionBooleanExpressionMember(TypedDict, closed=True):
    BooleanExpression: "capo_sesv2.types.contact_attribute_boolean_expression.ContactAttributeBooleanExpression"


class ContactAttributeExpressionDateExpressionMember(TypedDict, closed=True):
    DateExpression: "capo_sesv2.types.contact_attribute_date_expression.ContactAttributeDateExpression"


class ContactAttributeExpressionExistenceExpressionMember(TypedDict, closed=True):
    ExistenceExpression: "capo_sesv2.types.contact_attribute_existence_expression.ContactAttributeExistenceExpression"


ContactAttributeExpression: TypeAlias = (
    ContactAttributeExpressionStringExpressionMember
    | ContactAttributeExpressionNumberExpressionMember
    | ContactAttributeExpressionBooleanExpressionMember
    | ContactAttributeExpressionDateExpressionMember
    | ContactAttributeExpressionExistenceExpressionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeExpression) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContactAttributeExpression: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringExpression" in value:
        import capo_sesv2.types.contact_attribute_string_expression

        return {
            "StringExpression": capo_sesv2.types.contact_attribute_string_expression._serialize_json(
                value["StringExpression"]
            )
        }
    elif "NumberExpression" in value:
        import capo_sesv2.types.contact_attribute_number_expression

        return {
            "NumberExpression": capo_sesv2.types.contact_attribute_number_expression._serialize_json(
                value["NumberExpression"]
            )
        }
    elif "BooleanExpression" in value:
        import capo_sesv2.types.contact_attribute_boolean_expression

        return {
            "BooleanExpression": capo_sesv2.types.contact_attribute_boolean_expression._serialize_json(
                value["BooleanExpression"]
            )
        }
    elif "DateExpression" in value:
        import capo_sesv2.types.contact_attribute_date_expression

        return {
            "DateExpression": capo_sesv2.types.contact_attribute_date_expression._serialize_json(
                value["DateExpression"]
            )
        }
    elif "ExistenceExpression" in value:
        import capo_sesv2.types.contact_attribute_existence_expression

        return {
            "ExistenceExpression": capo_sesv2.types.contact_attribute_existence_expression._serialize_json(
                value["ExistenceExpression"]
            )
        }
    else:
        raise SerializationError("ContactAttributeExpression: no variant present")


def _redact_sensitive(value: ContactAttributeExpression) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "StringExpression" in value:
        import capo_sesv2.types.contact_attribute_string_expression

        out["StringExpression"] = (
            capo_sesv2.types.contact_attribute_string_expression._redact_sensitive(
                value["StringExpression"]
            )
        )
    if "NumberExpression" in value:
        import capo_sesv2.types.contact_attribute_number_expression

        out["NumberExpression"] = (
            capo_sesv2.types.contact_attribute_number_expression._redact_sensitive(
                value["NumberExpression"]
            )
        )
    if "DateExpression" in value:
        import capo_sesv2.types.contact_attribute_date_expression

        out["DateExpression"] = (
            capo_sesv2.types.contact_attribute_date_expression._redact_sensitive(
                value["DateExpression"]
            )
        )
    return out
