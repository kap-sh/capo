"""Generated from Smithy shape ``com.amazonaws.detective#DatasourcePackageUsageInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.byte_value
    import capo_detective.types.timestamp


class DatasourcePackageUsageInfo(TypedDict, closed=True):
    volume_usage_in_bytes: NotRequired["capo_detective.types.byte_value.ByteValue"]
    """<p>Total volume of data in bytes per day ingested for a given data source package.</p>"""
    volume_usage_update_time: NotRequired["capo_detective.types.timestamp.Timestamp"]
    """<p>The data and time when the member account data volume was last updated. The value is an ISO8601 formatted string. For example, <code>2021-08-18T16:35:56.284Z</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatasourcePackageUsageInfo:
    out: DatasourcePackageUsageInfo = {}  # type: ignore[typeddict-item]
    if data.get("VolumeUsageInBytes") is not None:
        out["volume_usage_in_bytes"] = data["VolumeUsageInBytes"]
    if data.get("VolumeUsageUpdateTime") is not None:
        import capo_detective.types.timestamp

        out["volume_usage_update_time"] = (
            capo_detective.types.timestamp._deserialize_json(
                data["VolumeUsageUpdateTime"]
            )
        )
    return out
