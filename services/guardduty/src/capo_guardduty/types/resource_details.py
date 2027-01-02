"""Generated from Smithy shape ``com.amazonaws.guardduty#ResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.instance_arn


class ResourceDetails(TypedDict, closed=True):
    instance_arn: NotRequired["capo_guardduty.types.instance_arn.InstanceArn"]
    """<p>Instance ARN that was scanned in the scan entry.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceDetails:
    out: ResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    return out
