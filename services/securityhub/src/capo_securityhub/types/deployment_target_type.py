"""Generated from Smithy shape ``com.amazonaws.securityhub#DeploymentTargetType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of target of a provider deployment. Valid values are as follows:</p> <ul> <li> <p> <code>ALL_ACCOUNTS</code> – The deployment targets all accounts in the organization.</p> </li> <li> <p> <code>ORGANIZATIONAL_UNITS</code> – The deployment targets the accounts in the specified organizational units (OUs).</p> </li> </ul>"""
DeploymentTargetType: TypeAlias = Literal[
    "ALL_ACCOUNTS",
    "ORGANIZATIONAL_UNITS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentTargetType) -> str:
    return value


def _deserialize_json(data: str) -> DeploymentTargetType:
    return cast(DeploymentTargetType, data)
