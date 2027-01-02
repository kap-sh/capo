"""Generated from Smithy shape ``com.amazonaws.emrserverless#LogTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.log_type_string

LogTypeList: TypeAlias = list["capo_emr_serverless.types.log_type_string.LogTypeString"]


# --- restJson1 ser/de ---
def _serialize_json(value: LogTypeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> LogTypeList:
    return [item for item in data if item is not None]
