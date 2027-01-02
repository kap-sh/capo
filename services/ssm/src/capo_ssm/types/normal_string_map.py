"""Generated from Smithy shape ``com.amazonaws.ssm#NormalStringMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.string

NormalStringMap: TypeAlias = dict[
    "capo_ssm.types.string.String", "capo_ssm.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NormalStringMap:
    out: NormalStringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
