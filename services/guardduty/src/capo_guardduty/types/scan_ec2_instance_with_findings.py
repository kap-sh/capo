"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanEc2InstanceWithFindings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.boolean


class ScanEc2InstanceWithFindings(TypedDict, closed=True):
    ebs_volumes: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Describes the configuration for scanning EBS volumes as data source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScanEc2InstanceWithFindings) -> dict:
    out: dict = {}
    if "ebs_volumes" in value:
        out["ebsVolumes"] = value["ebs_volumes"]
    return out
