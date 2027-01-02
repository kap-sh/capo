"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CapabilityReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.capability_report_endpoints
    import capo_iot_managed_integrations.types.capability_report_version
    import capo_iot_managed_integrations.types.node_id


class CapabilityReport(TypedDict, closed=True):
    version: "capo_iot_managed_integrations.types.capability_report_version.CapabilityReportVersion"
    """<p>The version of the capability report.</p>"""
    node_id: NotRequired["capo_iot_managed_integrations.types.node_id.NodeId"]
    """<p>The numeric identifier of the node.</p>"""
    endpoints: "capo_iot_managed_integrations.types.capability_report_endpoints.CapabilityReportEndpoints"
    """<p>The endpoints used in the capability report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityReport) -> dict:
    out: dict = {}
    out["version"] = value["version"]
    if "node_id" in value:
        out["nodeId"] = value["node_id"]
    import capo_iot_managed_integrations.types.capability_report_endpoints

    out["endpoints"] = (
        capo_iot_managed_integrations.types.capability_report_endpoints._serialize_json(
            value["endpoints"]
        )
    )
    return out


def _deserialize_json(data: dict) -> CapabilityReport:
    out: CapabilityReport = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("endpoints") is not None:
        import capo_iot_managed_integrations.types.capability_report_endpoints

        out["endpoints"] = (
            capo_iot_managed_integrations.types.capability_report_endpoints._deserialize_json(
                data["endpoints"]
            )
        )
    else:
        out["endpoints"] = []
    return out
