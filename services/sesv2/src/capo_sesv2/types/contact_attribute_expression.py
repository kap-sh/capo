"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeExpression``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_sesv2.errors import DeserializationError, SerializationError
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
def serialize_json(value: ContactAttributeExpression) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContactAttributeExpression: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringExpression" in value:
        import capo_sesv2.types.contact_attribute_string_expression

        return {
            "StringExpression": capo_sesv2.types.contact_attribute_string_expression.serialize_json(
                value["StringExpression"]
            )
        }
    elif "NumberExpression" in value:
        import capo_sesv2.types.contact_attribute_number_expression

        return {
            "NumberExpression": capo_sesv2.types.contact_attribute_number_expression.serialize_json(
                value["NumberExpression"]
            )
        }
    elif "BooleanExpression" in value:
        import capo_sesv2.types.contact_attribute_boolean_expression

        return {
            "BooleanExpression": capo_sesv2.types.contact_attribute_boolean_expression.serialize_json(
                value["BooleanExpression"]
            )
        }
    elif "DateExpression" in value:
        import capo_sesv2.types.contact_attribute_date_expression

        return {
            "DateExpression": capo_sesv2.types.contact_attribute_date_expression.serialize_json(
                value["DateExpression"]
            )
        }
    elif "ExistenceExpression" in value:
        import capo_sesv2.types.contact_attribute_existence_expression

        return {
            "ExistenceExpression": capo_sesv2.types.contact_attribute_existence_expression.serialize_json(
                value["ExistenceExpression"]
            )
        }
    else:
        raise SerializationError("ContactAttributeExpression: no variant present")


def deserialize_json(data: dict) -> ContactAttributeExpression:
    if data.get("StringExpression") is not None:
        import capo_sesv2.types.contact_attribute_string_expression

        return {
            "StringExpression": capo_sesv2.types.contact_attribute_string_expression.deserialize_json(
                data["StringExpression"]
            )
        }
    elif data.get("NumberExpression") is not None:
        import capo_sesv2.types.contact_attribute_number_expression

        return {
            "NumberExpression": capo_sesv2.types.contact_attribute_number_expression.deserialize_json(
                data["NumberExpression"]
            )
        }
    elif data.get("BooleanExpression") is not None:
        import capo_sesv2.types.contact_attribute_boolean_expression

        return {
            "BooleanExpression": capo_sesv2.types.contact_attribute_boolean_expression.deserialize_json(
                data["BooleanExpression"]
            )
        }
    elif data.get("DateExpression") is not None:
        import capo_sesv2.types.contact_attribute_date_expression

        return {
            "DateExpression": capo_sesv2.types.contact_attribute_date_expression.deserialize_json(
                data["DateExpression"]
            )
        }
    elif data.get("ExistenceExpression") is not None:
        import capo_sesv2.types.contact_attribute_existence_expression

        return {
            "ExistenceExpression": capo_sesv2.types.contact_attribute_existence_expression.deserialize_json(
                data["ExistenceExpression"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ContactAttributeExpression: no recognized variant key"
        )


def redact_sensitive(value: ContactAttributeExpression) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "StringExpression" in value:
        import capo_sesv2.types.contact_attribute_string_expression

        out["StringExpression"] = (
            capo_sesv2.types.contact_attribute_string_expression.redact_sensitive(
                value["StringExpression"]
            )
        )
    if "NumberExpression" in value:
        import capo_sesv2.types.contact_attribute_number_expression

        out["NumberExpression"] = (
            capo_sesv2.types.contact_attribute_number_expression.redact_sensitive(
                value["NumberExpression"]
            )
        )
    if "DateExpression" in value:
        import capo_sesv2.types.contact_attribute_date_expression

        out["DateExpression"] = (
            capo_sesv2.types.contact_attribute_date_expression.redact_sensitive(
                value["DateExpression"]
            )
        )
    return out
