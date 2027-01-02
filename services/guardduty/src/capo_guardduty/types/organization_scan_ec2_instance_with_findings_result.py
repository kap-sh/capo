"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationScanEc2InstanceWithFindingsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.organization_ebs_volumes_result


class OrganizationScanEc2InstanceWithFindingsResult(TypedDict, closed=True):
    ebs_volumes: NotRequired[
        "capo_guardduty.types.organization_ebs_volumes_result.OrganizationEbsVolumesResult"
    ]
    """<p>Describes the configuration for scanning EBS volumes for an organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationScanEc2InstanceWithFindingsResult:
    out: OrganizationScanEc2InstanceWithFindingsResult = {}  # type: ignore[typeddict-item]
    if data.get("ebsVolumes") is not None:
        import capo_guardduty.types.organization_ebs_volumes_result

        out["ebs_volumes"] = (
            capo_guardduty.types.organization_ebs_volumes_result._deserialize_json(
                data["ebsVolumes"]
            )
        )
    return out
