"""Generated from Smithy shape ``com.amazonaws.securityhub#ProvisioningStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The provisioning status that a provider sends. Valid values are as follows:</p> <ul> <li> <p> <code>ACKNOWLEDGED</code> – The provider received the provisioning request.</p> </li> <li> <p> <code>IN_PROGRESS</code> – The provider provisions the tenant or the capability. The provider can send this status more than one time to update the provider parameters.</p> </li> <li> <p> <code>COMPLETED</code> – The provider completed the provisioning.</p> </li> <li> <p> <code>FAILED</code> – The provisioning failed. <code>FailedReason</code> describes the cause.</p> </li> </ul>"""
ProvisioningStatus: TypeAlias = Literal[
    "ACKNOWLEDGED",
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ProvisioningStatus) -> str:
    return value


def deserialize_json(data: str) -> ProvisioningStatus:
    return cast(ProvisioningStatus, data)
