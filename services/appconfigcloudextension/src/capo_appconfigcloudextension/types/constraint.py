"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#Constraint``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import DeserializationError
from capo_appconfigcloudextension.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.enum_constraint
    import capo_appconfigcloudextension.types.length_constraint
    import capo_appconfigcloudextension.types.pattern_constraint
    import capo_appconfigcloudextension.types.range_constraint
    import capo_appconfigcloudextension.types.type_constraint


class ConstraintRequiredMember(TypedDict, closed=True):
    required: "bool"


class ConstraintTypeMember(TypedDict, closed=True):
    type: "capo_appconfigcloudextension.types.type_constraint.TypeConstraint"


class ConstraintLengthMember(TypedDict, closed=True):
    length: "capo_appconfigcloudextension.types.length_constraint.LengthConstraint"


class ConstraintRangeMember(TypedDict, closed=True):
    range: "capo_appconfigcloudextension.types.range_constraint.RangeConstraint"


class ConstraintPatternMember(TypedDict, closed=True):
    pattern: "capo_appconfigcloudextension.types.pattern_constraint.PatternConstraint"


class ConstraintEnumMember(TypedDict, closed=True):
    enum: "capo_appconfigcloudextension.types.enum_constraint.EnumConstraint"


class ConstraintUnionMember(TypedDict, closed=True):
    union: "bool"


Constraint: TypeAlias = (
    ConstraintRequiredMember
    | ConstraintTypeMember
    | ConstraintLengthMember
    | ConstraintRangeMember
    | ConstraintPatternMember
    | ConstraintEnumMember
    | ConstraintUnionMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Constraint:
    if data.get("required") is not None:
        return {"required": data["required"]}
    elif data.get("type") is not None:
        import capo_appconfigcloudextension.types.type_constraint

        return {
            "type": capo_appconfigcloudextension.types.type_constraint._deserialize_aws_json_1_1(
                data["type"]
            )
        }
    elif data.get("length") is not None:
        import capo_appconfigcloudextension.types.length_constraint

        return {
            "length": capo_appconfigcloudextension.types.length_constraint._deserialize_aws_json_1_1(
                data["length"]
            )
        }
    elif data.get("range") is not None:
        import capo_appconfigcloudextension.types.range_constraint

        return {
            "range": capo_appconfigcloudextension.types.range_constraint._deserialize_aws_json_1_1(
                data["range"]
            )
        }
    elif data.get("pattern") is not None:
        import capo_appconfigcloudextension.types.pattern_constraint

        return {
            "pattern": capo_appconfigcloudextension.types.pattern_constraint._deserialize_aws_json_1_1(
                data["pattern"]
            )
        }
    elif data.get("enum") is not None:
        import capo_appconfigcloudextension.types.enum_constraint

        return {
            "enum": capo_appconfigcloudextension.types.enum_constraint._deserialize_aws_json_1_1(
                data["enum"]
            )
        }
    elif data.get("union") is not None:
        return {"union": data["union"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Constraint: no recognized variant key")
