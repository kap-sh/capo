"""Generated from Smithy shape ``com.amazonaws.organizations#Paths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.path

Paths: TypeAlias = list["capo_organizations.types.path.Path"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Paths:
    return [item for item in data if item is not None]
