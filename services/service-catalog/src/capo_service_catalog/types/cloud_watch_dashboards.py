"""Generated from Smithy shape ``com.amazonaws.servicecatalog#CloudWatchDashboards``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.cloud_watch_dashboard

CloudWatchDashboards: TypeAlias = list[
    "capo_service_catalog.types.cloud_watch_dashboard.CloudWatchDashboard"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CloudWatchDashboards:
    import capo_service_catalog.types.cloud_watch_dashboard

    out: CloudWatchDashboards = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.cloud_watch_dashboard._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CloudWatchDashboards:
    import capo_service_catalog.types.cloud_watch_dashboard

    out: CloudWatchDashboards = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.cloud_watch_dashboard._deserialize_cbor(item)
        )
    return out
