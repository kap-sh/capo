"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssociateServiceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_id
    import capo_devops_agent.types.association_capabilities
    import capo_devops_agent.types.notification_policy
    import capo_devops_agent.types.service_configuration
    import capo_devops_agent.types.service_id


class AssociateServiceInput(TypedDict, closed=True):
    agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the AgentSpace</p>"""
    service_id: "capo_devops_agent.types.service_id.ServiceId"
    """<p>The unique identifier of the service.</p>"""
    configuration: "capo_devops_agent.types.service_configuration.ServiceConfiguration"
    """<p>The configuration that directs how AgentSpace interacts with the given service.</p>"""
    capabilities: NotRequired[
        "capo_devops_agent.types.association_capabilities.AssociationCapabilities"
    ]
    """<p>Enabled capabilities for this association.</p>"""
    notification_policy: NotRequired[
        "capo_devops_agent.types.notification_policy.NotificationPolicy"
    ]
    """<p>The notification policy to set on the new association. If you omit it, the association receives every notification.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateServiceInput) -> dict:
    out: dict = {}
    out["serviceId"] = value["service_id"]
    import capo_devops_agent.types.service_configuration

    out["configuration"] = (
        capo_devops_agent.types.service_configuration._serialize_json(
            value["configuration"]
        )
    )
    if "capabilities" in value:
        import capo_devops_agent.types.association_capabilities

        out["capabilities"] = (
            capo_devops_agent.types.association_capabilities._serialize_json(
                value["capabilities"]
            )
        )
    if "notification_policy" in value:
        import capo_devops_agent.types.notification_policy

        out["notificationPolicy"] = (
            capo_devops_agent.types.notification_policy._serialize_json(
                value["notification_policy"]
            )
        )
    return out


def _redact_sensitive(value: AssociateServiceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration" in value:
        import capo_devops_agent.types.service_configuration

        out["configuration"] = (
            capo_devops_agent.types.service_configuration._redact_sensitive(
                value["configuration"]
            )
        )
    return out
