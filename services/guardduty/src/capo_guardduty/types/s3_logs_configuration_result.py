"""Generated from Smithy shape ``com.amazonaws.guardduty#S3LogsConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.data_source_status


class S3LogsConfigurationResult(TypedDict, closed=True):
    status: NotRequired["capo_guardduty.types.data_source_status.DataSourceStatus"]
    """<p>A value that describes whether S3 data event logs are automatically enabled for new members of the organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3LogsConfigurationResult:
    out: S3LogsConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_guardduty.types.data_source_status

        out["status"] = capo_guardduty.types.data_source_status._deserialize_json(
            data["status"]
        )
    return out
