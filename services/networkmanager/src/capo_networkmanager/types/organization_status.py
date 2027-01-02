"""Generated from Smithy shape ``com.amazonaws.networkmanager#OrganizationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.account_status_list
    import capo_networkmanager.types.organization_aws_service_access_status
    import capo_networkmanager.types.organization_id
    import capo_networkmanager.types.slr_deployment_status


class OrganizationStatus(TypedDict, closed=True):
    organization_id: NotRequired[
        "capo_networkmanager.types.organization_id.OrganizationId"
    ]
    """<p>The ID of an Amazon Web Services Organization.</p>"""
    organization_aws_service_access_status: NotRequired[
        "capo_networkmanager.types.organization_aws_service_access_status.OrganizationAwsServiceAccessStatus"
    ]
    """<p>The status of the organization's AWS service access. This will be <code>ENABLED</code> or <code>DISABLED</code>.</p>"""
    slr_deployment_status: NotRequired[
        "capo_networkmanager.types.slr_deployment_status.SLRDeploymentStatus"
    ]
    """<p>The status of the SLR deployment for the account. This will be either <code>SUCCEEDED</code> or <code>IN_PROGRESS</code>.</p>"""
    account_status_list: NotRequired[
        "capo_networkmanager.types.account_status_list.AccountStatusList"
    ]
    """<p>The current service-linked role (SLR) deployment status for an Amazon Web Services Organization's accounts. This will be either <code>SUCCEEDED</code> or <code>IN_PROGRESS</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationStatus:
    out: OrganizationStatus = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationId") is not None:
        out["organization_id"] = data["OrganizationId"]
    if data.get("OrganizationAwsServiceAccessStatus") is not None:
        out["organization_aws_service_access_status"] = data[
            "OrganizationAwsServiceAccessStatus"
        ]
    if data.get("SLRDeploymentStatus") is not None:
        out["slr_deployment_status"] = data["SLRDeploymentStatus"]
    if data.get("AccountStatusList") is not None:
        import capo_networkmanager.types.account_status_list

        out["account_status_list"] = (
            capo_networkmanager.types.account_status_list._deserialize_json(
                data["AccountStatusList"]
            )
        )
    return out
