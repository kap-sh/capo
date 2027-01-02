"""Generated from Smithy shape ``com.amazonaws.securityhub#AutoDeploymentRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_region

AutoDeploymentRegionList: TypeAlias = list[
    "capo_securityhub.types.auto_deployment_region.AutoDeploymentRegion"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoDeploymentRegionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AutoDeploymentRegionList:
    return [item for item in data if item is not None]
