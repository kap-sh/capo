"""Generated from Smithy shape ``com.amazonaws.emrserverless#PolicyArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.arn

PolicyArnList: TypeAlias = list["capo_emr_serverless.types.arn.Arn"]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PolicyArnList:
    return [item for item in data if item is not None]
