"""Generated from Smithy shape ``com.amazonaws.iot#Principals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.principal_arn

Principals: TypeAlias = list["capo_iot.types.principal_arn.PrincipalArn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Principals:
    return [item for item in data if item is not None]
