"""Generated from Smithy shape ``com.amazonaws.devicefarm#Runs``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.run

Runs: TypeAlias = list["capo_device_farm.types.run.Run"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Runs:
    import capo_device_farm.types.run

    out: Runs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.run._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Runs) -> list[Any]:
    import capo_device_farm.types.run

    return [capo_device_farm.types.run._redact_sensitive(item) for item in value]
