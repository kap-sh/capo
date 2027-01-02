"""Generated from Smithy shape ``com.amazonaws.connect#Expression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.attribute_condition
    import capo_connect.types.expressions


class Expression(TypedDict, closed=True):
    attribute_condition: NotRequired[
        "capo_connect.types.attribute_condition.AttributeCondition"
    ]
    """<p>An object to specify the predefined attribute condition.</p>"""
    and_expression: NotRequired["capo_connect.types.expressions.Expressions"]
    """<p>List of routing expressions which will be AND-ed together.</p>"""
    or_expression: NotRequired["capo_connect.types.expressions.Expressions"]
    """<p>List of routing expressions which will be OR-ed together.</p>"""
    not_attribute_condition: NotRequired[
        "capo_connect.types.attribute_condition.AttributeCondition"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: Expression) -> dict:
    out: dict = {}
    if "attribute_condition" in value:
        import capo_connect.types.attribute_condition

        out["AttributeCondition"] = (
            capo_connect.types.attribute_condition._serialize_json(
                value["attribute_condition"]
            )
        )
    if "and_expression" in value:
        import capo_connect.types.expressions

        out["AndExpression"] = capo_connect.types.expressions._serialize_json(
            value["and_expression"]
        )
    if "or_expression" in value:
        import capo_connect.types.expressions

        out["OrExpression"] = capo_connect.types.expressions._serialize_json(
            value["or_expression"]
        )
    if "not_attribute_condition" in value:
        import capo_connect.types.attribute_condition

        out["NotAttributeCondition"] = (
            capo_connect.types.attribute_condition._serialize_json(
                value["not_attribute_condition"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Expression:
    out: Expression = {}  # type: ignore[typeddict-item]
    if data.get("AttributeCondition") is not None:
        import capo_connect.types.attribute_condition

        out["attribute_condition"] = (
            capo_connect.types.attribute_condition._deserialize_json(
                data["AttributeCondition"]
            )
        )
    if data.get("AndExpression") is not None:
        import capo_connect.types.expressions

        out["and_expression"] = capo_connect.types.expressions._deserialize_json(
            data["AndExpression"]
        )
    if data.get("OrExpression") is not None:
        import capo_connect.types.expressions

        out["or_expression"] = capo_connect.types.expressions._deserialize_json(
            data["OrExpression"]
        )
    if data.get("NotAttributeCondition") is not None:
        import capo_connect.types.attribute_condition

        out["not_attribute_condition"] = (
            capo_connect.types.attribute_condition._deserialize_json(
                data["NotAttributeCondition"]
            )
        )
    return out
