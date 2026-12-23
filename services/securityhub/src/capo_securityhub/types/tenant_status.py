"""Generated from Smithy shape ``com.amazonaws.securityhub#TenantStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a provider tenant. Valid values are as follows:</p> <ul> <li> <p> <code>PROVIDER_PROVISIONING_IN_PROGRESS</code> – The provider is provisioning your tenant.</p> </li> <li> <p> <code>PROVIDER_PROVISIONING_COMPLETED</code> – The provider completed the provisioning of your tenant.</p> </li> <li> <p> <code>PROVIDER_PROVISIONING_FAILED</code> – The provisioning of your tenant failed. <code>TenantStatusReason</code> describes the cause.</p> </li> <li> <p> <code>DELETED</code> – You deleted the tenant.</p> </li> </ul> <p>For the meaning of each status, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status">Tenant statuses</a> in the <i>Security Hub User Guide</i>.</p>"""
TenantStatus: TypeAlias = Literal[
    "PROVIDER_PROVISIONING_IN_PROGRESS",
    "PROVIDER_PROVISIONING_COMPLETED",
    "PROVIDER_PROVISIONING_FAILED",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: TenantStatus) -> str:
    return value


def deserialize_json(data: str) -> TenantStatus:
    return cast(TenantStatus, data)
