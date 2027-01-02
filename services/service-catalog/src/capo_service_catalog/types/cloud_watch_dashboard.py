"""Generated from Smithy shape ``com.amazonaws.servicecatalog#CloudWatchDashboard``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.cloud_watch_dashboard_name


class CloudWatchDashboard(TypedDict, closed=True):
    name: NotRequired[
        "capo_service_catalog.types.cloud_watch_dashboard_name.CloudWatchDashboardName"
    ]
    """<p>The name of the CloudWatch dashboard.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CloudWatchDashboard:
    out: CloudWatchDashboard = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CloudWatchDashboard:
    out: CloudWatchDashboard = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
