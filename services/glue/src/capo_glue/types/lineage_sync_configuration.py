"""Generated from Smithy shape ``com.amazonaws.glue#LineageSyncConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.managed_crawler_details
    import capo_glue.types.sync_refresh_interval_minutes
    import capo_glue.types.sync_status


class LineageSyncConfiguration(TypedDict, closed=True):
    status: "capo_glue.types.sync_status.SyncStatus"
    """<p>Whether lineage synchronization is <code>ENABLED</code> or <code>DISABLED</code>.</p>"""
    refresh_interval_minutes: NotRequired[
        "capo_glue.types.sync_refresh_interval_minutes.SyncRefreshIntervalMinutes"
    ]
    """<p>How often lineage is synchronized, in minutes. The minimum is 1440 (one day) and the maximum is 10080 (seven days).</p>"""
    managed_crawler_details: NotRequired[
        "capo_glue.types.managed_crawler_details.ManagedCrawlerDetails"
    ]
    """<p>Details of the managed crawler that performs lineage synchronization.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LineageSyncConfiguration) -> dict:
    out: dict = {}
    import capo_glue.types.sync_status

    out["Status"] = capo_glue.types.sync_status._serialize_aws_json_1_1(value["status"])
    if "refresh_interval_minutes" in value:
        out["RefreshIntervalMinutes"] = value["refresh_interval_minutes"]
    if "managed_crawler_details" in value:
        import capo_glue.types.managed_crawler_details

        out["ManagedCrawlerDetails"] = (
            capo_glue.types.managed_crawler_details._serialize_aws_json_1_1(
                value["managed_crawler_details"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LineageSyncConfiguration:
    out: LineageSyncConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_glue.types.sync_status

        out["status"] = capo_glue.types.sync_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_glue.types.sync_status.SyncStatus", "")
    if data.get("RefreshIntervalMinutes") is not None:
        out["refresh_interval_minutes"] = data["RefreshIntervalMinutes"]
    if data.get("ManagedCrawlerDetails") is not None:
        import capo_glue.types.managed_crawler_details

        out["managed_crawler_details"] = (
            capo_glue.types.managed_crawler_details._deserialize_aws_json_1_1(
                data["ManagedCrawlerDetails"]
            )
        )
    return out
