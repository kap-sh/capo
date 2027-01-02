"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationScanEc2InstanceWithFindings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.organization_ebs_volumes


class OrganizationScanEc2InstanceWithFindings(TypedDict, closed=True):
    ebs_volumes: NotRequired[
        "capo_guardduty.types.organization_ebs_volumes.OrganizationEbsVolumes"
    ]
    """<p>Whether scanning EBS volumes should be auto-enabled for new members joining the organization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationScanEc2InstanceWithFindings) -> dict:
    out: dict = {}
    if "ebs_volumes" in value:
        import capo_guardduty.types.organization_ebs_volumes

        out["ebsVolumes"] = (
            capo_guardduty.types.organization_ebs_volumes._serialize_json(
                value["ebs_volumes"]
            )
        )
    return out
