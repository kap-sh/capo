"""Generated from Smithy shape ``com.amazonaws.securityhub#AutoDeploymentOrganizationalUnitIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_organizational_unit_id

AutoDeploymentOrganizationalUnitIdList: TypeAlias = list[
    "capo_securityhub.types.auto_deployment_organizational_unit_id.AutoDeploymentOrganizationalUnitId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoDeploymentOrganizationalUnitIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AutoDeploymentOrganizationalUnitIdList:
    return [item for item in data if item is not None]
