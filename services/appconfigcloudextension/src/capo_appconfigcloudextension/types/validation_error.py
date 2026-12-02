"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ValidationError``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import DeserializationError, SerializationError
from capo_appconfigcloudextension.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.field_constraint
    import capo_appconfigcloudextension.types.semantic_error


class ValidationErrorFieldConstraintMember(TypedDict, closed=True):
    fieldConstraint: (
        "capo_appconfigcloudextension.types.field_constraint.FieldConstraint"
    )


class ValidationErrorSemanticErrorMember(TypedDict, closed=True):
    semanticError: "capo_appconfigcloudextension.types.semantic_error.SemanticError"


ValidationError: TypeAlias = (
    ValidationErrorFieldConstraintMember
    | ValidationErrorSemanticErrorMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ValidationError) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ValidationError: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "fieldConstraint" in value:
        import capo_appconfigcloudextension.types.field_constraint

        return {
            "fieldConstraint": capo_appconfigcloudextension.types.field_constraint.serialize_aws_json_1_1(
                value["fieldConstraint"]
            )
        }
    elif "semanticError" in value:
        import capo_appconfigcloudextension.types.semantic_error

        return {
            "semanticError": capo_appconfigcloudextension.types.semantic_error.serialize_aws_json_1_1(
                value["semanticError"]
            )
        }
    else:
        raise SerializationError("ValidationError: no variant present")


def deserialize_aws_json_1_1(data: dict) -> ValidationError:
    if data.get("fieldConstraint") is not None:
        import capo_appconfigcloudextension.types.field_constraint

        return {
            "fieldConstraint": capo_appconfigcloudextension.types.field_constraint.deserialize_aws_json_1_1(
                data["fieldConstraint"]
            )
        }
    elif data.get("semanticError") is not None:
        import capo_appconfigcloudextension.types.semantic_error

        return {
            "semanticError": capo_appconfigcloudextension.types.semantic_error.deserialize_aws_json_1_1(
                data["semanticError"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ValidationError: no recognized variant key")
