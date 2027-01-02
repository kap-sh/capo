"""Generated from Smithy shape ``com.amazonaws.devicefarm#Rules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.rule

Rules: TypeAlias = list["capo_device_farm.types.rule.Rule"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Rules) -> list:
    import capo_device_farm.types.rule

    out: list = []
    for item in value:
        out.append(capo_device_farm.types.rule._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Rules:
    import capo_device_farm.types.rule

    out: Rules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.rule._deserialize_aws_json_1_1(item))
    return out
