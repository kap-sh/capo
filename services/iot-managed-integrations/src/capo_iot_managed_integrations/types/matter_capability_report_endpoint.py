"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MatterCapabilityReportEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_types
    import capo_iot_managed_integrations.types.endpoint_id
    import capo_iot_managed_integrations.types.matter_capability_report_clusters
    import capo_iot_managed_integrations.types.matter_capability_report_endpoint_client_clusters
    import capo_iot_managed_integrations.types.matter_capability_report_endpoint_parts
    import capo_iot_managed_integrations.types.matter_capability_report_endpoint_semantic_tags


class MatterCapabilityReportEndpoint(TypedDict, closed=True):
    id: "capo_iot_managed_integrations.types.endpoint_id.EndpointId"
    """<p>The id of the Amazon Web Services Matter capability report endpoint.</p>"""
    device_types: "capo_iot_managed_integrations.types.device_types.DeviceTypes"
    """<p>The type of device.</p>"""
    clusters: "capo_iot_managed_integrations.types.matter_capability_report_clusters.MatterCapabilityReportClusters"
    """<p>Matter clusters used in capability report.</p>"""
    parts: NotRequired[
        "capo_iot_managed_integrations.types.matter_capability_report_endpoint_parts.MatterCapabilityReportEndpointParts"
    ]
    """<p>Heirachy of child endpoints contained in the given endpoint.</p>"""
    semantic_tags: NotRequired[
        "capo_iot_managed_integrations.types.matter_capability_report_endpoint_semantic_tags.MatterCapabilityReportEndpointSemanticTags"
    ]
    """<p>Semantic information related to endpoint.</p>"""
    client_clusters: NotRequired[
        "capo_iot_managed_integrations.types.matter_capability_report_endpoint_client_clusters.MatterCapabilityReportEndpointClientClusters"
    ]
    """<p>Semantic information related to endpoint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MatterCapabilityReportEndpoint) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_iot_managed_integrations.types.device_types

    out["deviceTypes"] = (
        capo_iot_managed_integrations.types.device_types._serialize_json(
            value["device_types"]
        )
    )
    import capo_iot_managed_integrations.types.matter_capability_report_clusters

    out["clusters"] = (
        capo_iot_managed_integrations.types.matter_capability_report_clusters._serialize_json(
            value["clusters"]
        )
    )
    if "parts" in value:
        import capo_iot_managed_integrations.types.matter_capability_report_endpoint_parts

        out["parts"] = (
            capo_iot_managed_integrations.types.matter_capability_report_endpoint_parts._serialize_json(
                value["parts"]
            )
        )
    if "semantic_tags" in value:
        import capo_iot_managed_integrations.types.matter_capability_report_endpoint_semantic_tags

        out["semanticTags"] = (
            capo_iot_managed_integrations.types.matter_capability_report_endpoint_semantic_tags._serialize_json(
                value["semantic_tags"]
            )
        )
    if "client_clusters" in value:
        import capo_iot_managed_integrations.types.matter_capability_report_endpoint_client_clusters

        out["clientClusters"] = (
            capo_iot_managed_integrations.types.matter_capability_report_endpoint_client_clusters._serialize_json(
                value["client_clusters"]
            )
        )
    return out
