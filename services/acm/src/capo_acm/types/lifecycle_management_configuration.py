"""Generated from Smithy shape ``com.amazonaws.acm#LifecycleManagementConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.lifecycle_management_status
    import capo_acm.types.provisioning_status
    import capo_acm.types.provisioning_status_reason


class LifecycleManagementConfiguration(TypedDict, closed=True):
    status: "capo_acm.types.lifecycle_management_status.LifecycleManagementStatus"
    """Whether Certificate actions for organizations are on. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. DISABLED until they are first turned on."""
    provisioning_status: "capo_acm.types.provisioning_status.ProvisioningStatus"
    """How far setup of Certificate actions for organizations has progressed in the organization's member accounts."""
    provisioning_status_reason: NotRequired[
        "capo_acm.types.provisioning_status_reason.ProvisioningStatusReason"
    ]
    """Why setup failed. Present only when ProvisioningStatus is FAILED."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LifecycleManagementConfiguration:
    out: LifecycleManagementConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_acm.types.lifecycle_management_status

        out["status"] = (
            capo_acm.types.lifecycle_management_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_acm.types.lifecycle_management_status.LifecycleManagementStatus", ""
        )
    if data.get("ProvisioningStatus") is not None:
        import capo_acm.types.provisioning_status

        out["provisioning_status"] = (
            capo_acm.types.provisioning_status._deserialize_aws_json_1_1(
                data["ProvisioningStatus"]
            )
        )
    else:
        import typing

        out["provisioning_status"] = typing.cast(
            "capo_acm.types.provisioning_status.ProvisioningStatus", ""
        )
    if data.get("ProvisioningStatusReason") is not None:
        import capo_acm.types.provisioning_status_reason

        out["provisioning_status_reason"] = (
            capo_acm.types.provisioning_status_reason._deserialize_aws_json_1_1(
                data["ProvisioningStatusReason"]
            )
        )
    return out
