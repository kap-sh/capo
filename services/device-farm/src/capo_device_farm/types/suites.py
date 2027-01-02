"""Generated from Smithy shape ``com.amazonaws.devicefarm#Suites``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.suite

Suites: TypeAlias = list["capo_device_farm.types.suite.Suite"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Suites:
    import capo_device_farm.types.suite

    out: Suites = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.suite._deserialize_aws_json_1_1(item))
    return out
