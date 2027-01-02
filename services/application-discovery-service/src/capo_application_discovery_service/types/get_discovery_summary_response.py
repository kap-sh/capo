"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#GetDiscoverySummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.customer_agent_info
    import capo_application_discovery_service.types.customer_agentless_collector_info
    import capo_application_discovery_service.types.customer_connector_info
    import capo_application_discovery_service.types.customer_me_collector_info
    import capo_application_discovery_service.types.long


class GetDiscoverySummaryResponse(TypedDict, closed=True):
    servers: "capo_application_discovery_service.types.long.Long"
    """<p>The number of servers discovered.</p>"""
    applications: "capo_application_discovery_service.types.long.Long"
    """<p>The number of applications discovered.</p>"""
    servers_mapped_to_applications: "capo_application_discovery_service.types.long.Long"
    """<p>The number of servers mapped to applications.</p>"""
    servers_mappedto_tags: "capo_application_discovery_service.types.long.Long"
    """<p>The number of servers mapped to tags.</p>"""
    agent_summary: NotRequired[
        "capo_application_discovery_service.types.customer_agent_info.CustomerAgentInfo"
    ]
    """<p>Details about discovered agents, including agent status and health.</p>"""
    connector_summary: NotRequired[
        "capo_application_discovery_service.types.customer_connector_info.CustomerConnectorInfo"
    ]
    """<p>Details about discovered connectors, including connector status and health.</p>"""
    me_collector_summary: NotRequired[
        "capo_application_discovery_service.types.customer_me_collector_info.CustomerMeCollectorInfo"
    ]
    """<p> Details about Migration Evaluator collectors, including collector status and health. </p>"""
    agentless_collector_summary: NotRequired[
        "capo_application_discovery_service.types.customer_agentless_collector_info.CustomerAgentlessCollectorInfo"
    ]
    """<p> Details about Agentless Collector collectors, including status. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDiscoverySummaryResponse:
    out: GetDiscoverySummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("servers") is not None:
        out["servers"] = data["servers"]
    else:
        out["servers"] = 0
    if data.get("applications") is not None:
        out["applications"] = data["applications"]
    else:
        out["applications"] = 0
    if data.get("serversMappedToApplications") is not None:
        out["servers_mapped_to_applications"] = data["serversMappedToApplications"]
    else:
        out["servers_mapped_to_applications"] = 0
    if data.get("serversMappedtoTags") is not None:
        out["servers_mappedto_tags"] = data["serversMappedtoTags"]
    else:
        out["servers_mappedto_tags"] = 0
    if data.get("agentSummary") is not None:
        import capo_application_discovery_service.types.customer_agent_info

        out["agent_summary"] = (
            capo_application_discovery_service.types.customer_agent_info._deserialize_aws_json_1_1(
                data["agentSummary"]
            )
        )
    if data.get("connectorSummary") is not None:
        import capo_application_discovery_service.types.customer_connector_info

        out["connector_summary"] = (
            capo_application_discovery_service.types.customer_connector_info._deserialize_aws_json_1_1(
                data["connectorSummary"]
            )
        )
    if data.get("meCollectorSummary") is not None:
        import capo_application_discovery_service.types.customer_me_collector_info

        out["me_collector_summary"] = (
            capo_application_discovery_service.types.customer_me_collector_info._deserialize_aws_json_1_1(
                data["meCollectorSummary"]
            )
        )
    if data.get("agentlessCollectorSummary") is not None:
        import capo_application_discovery_service.types.customer_agentless_collector_info

        out["agentless_collector_summary"] = (
            capo_application_discovery_service.types.customer_agentless_collector_info._deserialize_aws_json_1_1(
                data["agentlessCollectorSummary"]
            )
        )
    return out
