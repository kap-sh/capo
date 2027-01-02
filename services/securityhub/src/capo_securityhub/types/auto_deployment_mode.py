"""Generated from Smithy shape ``com.amazonaws.securityhub#AutoDeploymentMode``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether a provider deployment starts automatically. Valid values are as follows:</p> <ul> <li> <p> <code>ENABLED</code> – Security Hub starts the deployment after the provider completes the provisioning.</p> </li> <li> <p> <code>DISABLED</code> – You start the deployment with <code>StartProviderDeployment</code>.</p> </li> </ul>"""
AutoDeploymentMode: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoDeploymentMode) -> str:
    return value


def _deserialize_json(data: str) -> AutoDeploymentMode:
    return cast(AutoDeploymentMode, data)
