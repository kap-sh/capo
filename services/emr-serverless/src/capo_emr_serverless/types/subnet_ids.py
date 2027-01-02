"""Generated from Smithy shape ``com.amazonaws.emrserverless#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.subnet_string

SubnetIds: TypeAlias = list["capo_emr_serverless.types.subnet_string.SubnetString"]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
