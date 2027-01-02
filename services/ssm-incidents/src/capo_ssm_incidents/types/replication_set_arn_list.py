"""Generated from Smithy shape ``com.amazonaws.ssmincidents#ReplicationSetArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn

ReplicationSetArnList: TypeAlias = list["capo_ssm_incidents.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReplicationSetArnList:
    return [item for item in data if item is not None]
