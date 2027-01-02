"""Generated from Smithy shape ``com.amazonaws.odb#UpdateExascaleCloudExadataInfrastructureOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_status


class UpdateExascaleCloudExadataInfrastructureOutput(TypedDict, closed=True):
    display_name: NotRequired["str"]
    """<p>The user-friendly name of the updated Exadata infrastructure.</p>"""
    status: NotRequired["capo_odb.types.resource_status.ResourceStatus"]
    """<p>The current status of the Exadata infrastructure after the update operation.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the status of the Exadata infrastructure after the update operation.</p>"""
    cloud_exadata_infrastructure_id: "str"
    """<p>The unique identifier of the updated Exadata infrastructure.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> UpdateExascaleCloudExadataInfrastructureOutput:
    out: UpdateExascaleCloudExadataInfrastructureOutput = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("status") is not None:
        import capo_odb.types.resource_status

        out["status"] = capo_odb.types.resource_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("cloudExadataInfrastructureId") is not None:
        out["cloud_exadata_infrastructure_id"] = data["cloudExadataInfrastructureId"]
    else:
        out["cloud_exadata_infrastructure_id"] = ""
    return out
