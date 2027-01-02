"""Generated from Smithy shape ``com.amazonaws.guardduty#CloudTrailConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.data_source_status


class CloudTrailConfigurationResult(TypedDict, closed=True):
    status: NotRequired["capo_guardduty.types.data_source_status.DataSourceStatus"]
    """<p>Describes whether CloudTrail is enabled as a data source for the detector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CloudTrailConfigurationResult:
    out: CloudTrailConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_guardduty.types.data_source_status

        out["status"] = capo_guardduty.types.data_source_status._deserialize_json(
            data["status"]
        )
    return out
