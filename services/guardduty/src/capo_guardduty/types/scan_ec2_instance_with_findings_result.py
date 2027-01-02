"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanEc2InstanceWithFindingsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.ebs_volumes_result


class ScanEc2InstanceWithFindingsResult(TypedDict, closed=True):
    ebs_volumes: NotRequired["capo_guardduty.types.ebs_volumes_result.EbsVolumesResult"]
    """<p>Describes the configuration of scanning EBS volumes as a data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanEc2InstanceWithFindingsResult:
    out: ScanEc2InstanceWithFindingsResult = {}  # type: ignore[typeddict-item]
    if data.get("ebsVolumes") is not None:
        import capo_guardduty.types.ebs_volumes_result

        out["ebs_volumes"] = capo_guardduty.types.ebs_volumes_result._deserialize_json(
            data["ebsVolumes"]
        )
    return out
