"""Generated from Smithy shape ``com.amazonaws.b2bi#X12ValidationRule``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_b2bi.errors import DeserializationError, SerializationError
from capo_b2bi.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_b2bi.types.x12_code_list_validation_rule
    import capo_b2bi.types.x12_element_length_validation_rule
    import capo_b2bi.types.x12_element_requirement_validation_rule


class X12ValidationRuleCodeListValidationRuleMember(TypedDict, closed=True):
    codeListValidationRule: (
        "capo_b2bi.types.x12_code_list_validation_rule.X12CodeListValidationRule"
    )


class X12ValidationRuleElementLengthValidationRuleMember(TypedDict, closed=True):
    elementLengthValidationRule: "capo_b2bi.types.x12_element_length_validation_rule.X12ElementLengthValidationRule"


class X12ValidationRuleElementRequirementValidationRuleMember(TypedDict, closed=True):
    elementRequirementValidationRule: "capo_b2bi.types.x12_element_requirement_validation_rule.X12ElementRequirementValidationRule"


X12ValidationRule: TypeAlias = (
    X12ValidationRuleCodeListValidationRuleMember
    | X12ValidationRuleElementLengthValidationRuleMember
    | X12ValidationRuleElementRequirementValidationRuleMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: X12ValidationRule) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"X12ValidationRule: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "codeListValidationRule" in value:
        import capo_b2bi.types.x12_code_list_validation_rule

        return {
            "codeListValidationRule": capo_b2bi.types.x12_code_list_validation_rule._serialize_aws_json_1_0(
                value["codeListValidationRule"]
            )
        }
    elif "elementLengthValidationRule" in value:
        import capo_b2bi.types.x12_element_length_validation_rule

        return {
            "elementLengthValidationRule": capo_b2bi.types.x12_element_length_validation_rule._serialize_aws_json_1_0(
                value["elementLengthValidationRule"]
            )
        }
    elif "elementRequirementValidationRule" in value:
        import capo_b2bi.types.x12_element_requirement_validation_rule

        return {
            "elementRequirementValidationRule": capo_b2bi.types.x12_element_requirement_validation_rule._serialize_aws_json_1_0(
                value["elementRequirementValidationRule"]
            )
        }
    else:
        raise SerializationError("X12ValidationRule: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> X12ValidationRule:
    if data.get("codeListValidationRule") is not None:
        import capo_b2bi.types.x12_code_list_validation_rule

        return {
            "codeListValidationRule": capo_b2bi.types.x12_code_list_validation_rule._deserialize_aws_json_1_0(
                data["codeListValidationRule"]
            )
        }
    elif data.get("elementLengthValidationRule") is not None:
        import capo_b2bi.types.x12_element_length_validation_rule

        return {
            "elementLengthValidationRule": capo_b2bi.types.x12_element_length_validation_rule._deserialize_aws_json_1_0(
                data["elementLengthValidationRule"]
            )
        }
    elif data.get("elementRequirementValidationRule") is not None:
        import capo_b2bi.types.x12_element_requirement_validation_rule

        return {
            "elementRequirementValidationRule": capo_b2bi.types.x12_element_requirement_validation_rule._deserialize_aws_json_1_0(
                data["elementRequirementValidationRule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("X12ValidationRule: no recognized variant key")
