"""Generated from Smithy shape ``com.amazonaws.costexplorer#ResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.ec2_resource_details


class ResourceDetails(TypedDict, closed=True):
    ec2_resource_details: NotRequired[
        "capo_cost_explorer.types.ec2_resource_details.EC2ResourceDetails"
    ]
    """<p>Details for the Amazon EC2 resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceDetails:
    out: ResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("EC2ResourceDetails") is not None:
        import capo_cost_explorer.types.ec2_resource_details

        out["ec2_resource_details"] = (
            capo_cost_explorer.types.ec2_resource_details._deserialize_aws_json_1_1(
                data["EC2ResourceDetails"]
            )
        )
    return out
