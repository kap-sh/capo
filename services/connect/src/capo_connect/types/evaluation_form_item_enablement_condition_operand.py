"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormItemEnablementConditionOperand``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_item_enablement_condition
    import capo_connect.types.evaluation_form_item_enablement_expression


class EvaluationFormItemEnablementConditionOperandExpressionMember(
    TypedDict, closed=True
):
    Expression: "capo_connect.types.evaluation_form_item_enablement_expression.EvaluationFormItemEnablementExpression"


class EvaluationFormItemEnablementConditionOperandConditionMember(
    TypedDict, closed=True
):
    Condition: "capo_connect.types.evaluation_form_item_enablement_condition.EvaluationFormItemEnablementCondition"


EvaluationFormItemEnablementConditionOperand: TypeAlias = (
    EvaluationFormItemEnablementConditionOperandExpressionMember
    | EvaluationFormItemEnablementConditionOperandConditionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormItemEnablementConditionOperand) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationFormItemEnablementConditionOperand: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Expression" in value:
        import capo_connect.types.evaluation_form_item_enablement_expression

        return {
            "Expression": capo_connect.types.evaluation_form_item_enablement_expression._serialize_json(
                value["Expression"]
            )
        }
    elif "Condition" in value:
        import capo_connect.types.evaluation_form_item_enablement_condition

        return {
            "Condition": capo_connect.types.evaluation_form_item_enablement_condition._serialize_json(
                value["Condition"]
            )
        }
    else:
        raise SerializationError(
            "EvaluationFormItemEnablementConditionOperand: no variant present"
        )


def _deserialize_json(data: dict) -> EvaluationFormItemEnablementConditionOperand:
    if data.get("Expression") is not None:
        import capo_connect.types.evaluation_form_item_enablement_expression

        return {
            "Expression": capo_connect.types.evaluation_form_item_enablement_expression._deserialize_json(
                data["Expression"]
            )
        }
    elif data.get("Condition") is not None:
        import capo_connect.types.evaluation_form_item_enablement_condition

        return {
            "Condition": capo_connect.types.evaluation_form_item_enablement_condition._deserialize_json(
                data["Condition"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EvaluationFormItemEnablementConditionOperand: no recognized variant key"
        )
