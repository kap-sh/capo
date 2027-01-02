"""Generated from Smithy shape ``com.amazonaws.guardduty#EbsVolumesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.data_source_status
    import capo_guardduty.types.string


class EbsVolumesResult(TypedDict, closed=True):
    status: NotRequired["capo_guardduty.types.data_source_status.DataSourceStatus"]
    """<p>Describes whether scanning EBS volumes is enabled as a data source.</p>"""
    reason: NotRequired["capo_guardduty.types.string.String"]
    """<p>Specifies the reason why scanning EBS volumes (Malware Protection) was not enabled as a data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EbsVolumesResult:
    out: EbsVolumesResult = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_guardduty.types.data_source_status

        out["status"] = capo_guardduty.types.data_source_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
