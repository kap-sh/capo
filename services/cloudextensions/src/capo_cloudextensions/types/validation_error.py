"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ValidationError``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.field_constraint
    import capo_cloudextensions.types.semantic_error


class ValidationErrorFieldConstraintMember(TypedDict, closed=True):
    fieldConstraint: "capo_cloudextensions.types.field_constraint.FieldConstraint"


class ValidationErrorSemanticErrorMember(TypedDict, closed=True):
    semanticError: "capo_cloudextensions.types.semantic_error.SemanticError"


ValidationError: TypeAlias = (
    ValidationErrorFieldConstraintMember
    | ValidationErrorSemanticErrorMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationError:
    if data.get("fieldConstraint") is not None:
        import capo_cloudextensions.types.field_constraint

        return {
            "fieldConstraint": capo_cloudextensions.types.field_constraint._deserialize_json(
                data["fieldConstraint"]
            )
        }
    elif data.get("semanticError") is not None:
        import capo_cloudextensions.types.semantic_error

        return {
            "semanticError": capo_cloudextensions.types.semantic_error._deserialize_json(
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
