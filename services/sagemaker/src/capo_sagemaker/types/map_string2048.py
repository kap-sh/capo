"""Generated from Smithy shape ``com.amazonaws.sagemaker#MapString2048``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string2048

MapString2048: TypeAlias = dict[
    "capo_sagemaker.types.string2048.String2048",
    "capo_sagemaker.types.string2048.String2048",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MapString2048:
    out: MapString2048 = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
