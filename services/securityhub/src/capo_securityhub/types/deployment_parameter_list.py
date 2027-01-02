"""Generated from Smithy shape ``com.amazonaws.securityhub#DeploymentParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.deployment_parameter

DeploymentParameterList: TypeAlias = list[
    "capo_securityhub.types.deployment_parameter.DeploymentParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentParameterList) -> list:
    import capo_securityhub.types.deployment_parameter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.deployment_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DeploymentParameterList:
    import capo_securityhub.types.deployment_parameter

    out: DeploymentParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.deployment_parameter._deserialize_json(item))
    return out
