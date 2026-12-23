"""Generated from Smithy shape ``com.amazonaws.securityhub#GetProviderTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_id


class GetProviderTenantRequest(TypedDict, closed=True):
    tenant_id: (
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    )
    """<p>The identifier of the provider tenant to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProviderTenantRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProviderTenantRequest:
    out: GetProviderTenantRequest = {}  # type: ignore[typeddict-item]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    else:
        out["tenant_id"] = ""
    return out
