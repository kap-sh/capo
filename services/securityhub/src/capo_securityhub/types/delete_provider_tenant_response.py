"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteProviderTenantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_arn
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.auto_deployment_status_reason
    import capo_securityhub.types.tenant_status


class DeleteProviderTenantResponse(TypedDict, closed=True):
    tenant_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>The unique identifier of the provider tenant.</p>"""
    tenant_arn: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_arn.AutoDeploymentResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the provider tenant.</p>"""
    tenant_status: NotRequired["capo_securityhub.types.tenant_status.TenantStatus"]
    """<p>The status of the tenant after the delete request. The value is <code>DELETED</code>.</p>"""
    tenant_status_reason: NotRequired[
        "capo_securityhub.types.auto_deployment_status_reason.AutoDeploymentStatusReason"
    ]
    """<p>The cause of the current status, if one is available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProviderTenantResponse) -> dict:
    out: dict = {}
    if "tenant_id" in value:
        out["TenantId"] = value["tenant_id"]
    if "tenant_arn" in value:
        out["TenantArn"] = value["tenant_arn"]
    if "tenant_status" in value:
        import capo_securityhub.types.tenant_status

        out["TenantStatus"] = capo_securityhub.types.tenant_status.serialize_json(
            value["tenant_status"]
        )
    if "tenant_status_reason" in value:
        out["TenantStatusReason"] = value["tenant_status_reason"]
    return out


def deserialize_json(data: dict) -> DeleteProviderTenantResponse:
    out: DeleteProviderTenantResponse = {}  # type: ignore[typeddict-item]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("TenantArn") is not None:
        out["tenant_arn"] = data["TenantArn"]
    if data.get("TenantStatus") is not None:
        import capo_securityhub.types.tenant_status

        out["tenant_status"] = capo_securityhub.types.tenant_status.deserialize_json(
            data["TenantStatus"]
        )
    if data.get("TenantStatusReason") is not None:
        out["tenant_status_reason"] = data["TenantStatusReason"]
    return out
