"""Generated from Smithy shape ``com.amazonaws.securityhub#DeploymentTargets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_organizational_unit_id_list
    import capo_securityhub.types.deployment_target_type


class DeploymentTargets(TypedDict, closed=True):
    target_type: NotRequired[
        "capo_securityhub.types.deployment_target_type.DeploymentTargetType"
    ]
    """<p>The type of target. If the value is <code>ALL_ACCOUNTS</code>, the deployment targets all accounts in the organization. If the value is <code>ORGANIZATIONAL_UNITS</code>, the deployment targets the accounts in the OUs that you specify.</p>"""
    organizational_unit_ids: NotRequired[
        "capo_securityhub.types.auto_deployment_organizational_unit_id_list.AutoDeploymentOrganizationalUnitIdList"
    ]
    """<p>The IDs of the target OUs, or the ID of the organization root. If <code>TargetType</code> is <code>ALL_ACCOUNTS</code>, specify only the ID of the organization root (<code>r-*</code>). If <code>TargetType</code> is <code>ORGANIZATIONAL_UNITS</code>, specify 1–50 OU IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentTargets) -> dict:
    out: dict = {}
    if "target_type" in value:
        import capo_securityhub.types.deployment_target_type

        out["TargetType"] = (
            capo_securityhub.types.deployment_target_type._serialize_json(
                value["target_type"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_securityhub.types.auto_deployment_organizational_unit_id_list

        out["OrganizationalUnitIds"] = (
            capo_securityhub.types.auto_deployment_organizational_unit_id_list._serialize_json(
                value["organizational_unit_ids"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DeploymentTargets:
    out: DeploymentTargets = {}  # type: ignore[typeddict-item]
    if data.get("TargetType") is not None:
        import capo_securityhub.types.deployment_target_type

        out["target_type"] = (
            capo_securityhub.types.deployment_target_type._deserialize_json(
                data["TargetType"]
            )
        )
    if data.get("OrganizationalUnitIds") is not None:
        import capo_securityhub.types.auto_deployment_organizational_unit_id_list

        out["organizational_unit_ids"] = (
            capo_securityhub.types.auto_deployment_organizational_unit_id_list._deserialize_json(
                data["OrganizationalUnitIds"]
            )
        )
    return out
