"""Generated from Smithy shape ``com.amazonaws.devopsagent#DynatraceResourceList``."""

from typing import TypeAlias

DynatraceResourceList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: DynatraceResourceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> DynatraceResourceList:
    return [item for item in data if item is not None]
