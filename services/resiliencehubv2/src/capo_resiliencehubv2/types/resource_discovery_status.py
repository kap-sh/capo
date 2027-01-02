"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ResourceDiscoveryStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.resource_discovery_error_code
    import capo_resiliencehubv2.types.resource_discovery_run_status


class ResourceDiscoveryStatus(TypedDict, closed=True):
    status: NotRequired[
        "capo_resiliencehubv2.types.resource_discovery_run_status.ResourceDiscoveryRunStatus"
    ]
    """<p>The current status of resource discovery.</p>"""
    last_run_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of the last resource discovery run.</p>"""
    error_code: NotRequired[
        "capo_resiliencehubv2.types.resource_discovery_error_code.ResourceDiscoveryErrorCode"
    ]
    """<p>The error code if resource discovery failed.</p>"""
    error_message: NotRequired["str"]
    """<p>A message describing the error if resource discovery failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceDiscoveryStatus:
    out: ResourceDiscoveryStatus = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.resource_discovery_run_status

        out["status"] = (
            capo_resiliencehubv2.types.resource_discovery_run_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("lastRunAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["last_run_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["lastRunAt"]
            )
        )
    if data.get("errorCode") is not None:
        import capo_resiliencehubv2.types.resource_discovery_error_code

        out["error_code"] = (
            capo_resiliencehubv2.types.resource_discovery_error_code._deserialize_json(
                data["errorCode"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
