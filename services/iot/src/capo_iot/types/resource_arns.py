"""Generated from Smithy shape ``com.amazonaws.iot#ResourceArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.resource_arn
    import capo_iot.types.resource_logical_id

ResourceArns: TypeAlias = dict[
    "capo_iot.types.resource_logical_id.ResourceLogicalId",
    "capo_iot.types.resource_arn.ResourceArn",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceArns:
    out: ResourceArns = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
