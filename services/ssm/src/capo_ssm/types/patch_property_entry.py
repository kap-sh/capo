"""Generated from Smithy shape ``com.amazonaws.ssm#PatchPropertyEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.attribute_name
    import capo_ssm.types.attribute_value

PatchPropertyEntry: TypeAlias = dict[
    "capo_ssm.types.attribute_name.AttributeName",
    "capo_ssm.types.attribute_value.AttributeValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PatchPropertyEntry:
    out: PatchPropertyEntry = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
