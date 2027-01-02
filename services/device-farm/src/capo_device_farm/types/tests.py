"""Generated from Smithy shape ``com.amazonaws.devicefarm#Tests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.test

Tests: TypeAlias = list["capo_device_farm.types.test.Test"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Tests:
    import capo_device_farm.types.test

    out: Tests = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.test._deserialize_aws_json_1_1(item))
    return out
