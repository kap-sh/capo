"""Generated from Smithy shape ``com.amazonaws.guardduty#Ec2Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.ec2_instance_uids


class Ec2Image(TypedDict, closed=True):
    ec2_instance_uids: NotRequired[
        "capo_guardduty.types.ec2_instance_uids.Ec2InstanceUids"
    ]
    """<p>A list of unique identifiers for the compromised Amazon EC2 instances that were launched with the same Amazon Machine Image (AMI).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Ec2Image:
    out: Ec2Image = {}  # type: ignore[typeddict-item]
    if data.get("ec2InstanceUids") is not None:
        import capo_guardduty.types.ec2_instance_uids

        out["ec2_instance_uids"] = (
            capo_guardduty.types.ec2_instance_uids._deserialize_json(
                data["ec2InstanceUids"]
            )
        )
    return out
