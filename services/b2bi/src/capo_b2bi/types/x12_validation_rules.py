"""Generated from Smithy shape ``com.amazonaws.b2bi#X12ValidationRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.x12_validation_rule

X12ValidationRules: TypeAlias = list[
    "capo_b2bi.types.x12_validation_rule.X12ValidationRule"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: X12ValidationRules) -> list:
    import capo_b2bi.types.x12_validation_rule

    out: list = []
    for item in value:
        out.append(capo_b2bi.types.x12_validation_rule._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> X12ValidationRules:
    import capo_b2bi.types.x12_validation_rule

    out: X12ValidationRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.x12_validation_rule._deserialize_aws_json_1_0(item))
    return out
