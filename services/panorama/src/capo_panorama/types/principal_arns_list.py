"""Generated from Smithy shape ``com.amazonaws.panorama#PrincipalArnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.principal_arn

PrincipalArnsList: TypeAlias = list["capo_panorama.types.principal_arn.PrincipalArn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrincipalArnsList:
    return [item for item in data if item is not None]
