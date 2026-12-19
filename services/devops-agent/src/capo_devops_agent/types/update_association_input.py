"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateAssociationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_id
    import capo_devops_agent.types.association_capabilities
    import capo_devops_agent.types.association_id
    import capo_devops_agent.types.notification_policy
    import capo_devops_agent.types.service_configuration


class UpdateAssociationInput(TypedDict, closed=True):
    agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the AgentSpace</p>"""
    association_id: "capo_devops_agent.types.association_id.AssociationId"
    """<p>The unique identifier of the given association.</p>"""
    configuration: "capo_devops_agent.types.service_configuration.ServiceConfiguration"
    """<p>The configuration that directs how AgentSpace interacts with the given service. The entire configuration is replaced on update.</p>"""
    capabilities: NotRequired[
        "capo_devops_agent.types.association_capabilities.AssociationCapabilities"
    ]
    """<p>Enabled capabilities for this association.</p>"""
    notification_policy: NotRequired[
        "capo_devops_agent.types.notification_policy.NotificationPolicy"
    ]
    """<p>The notification policy to set on the association. It replaces the stored policy: a policy without <code>delivery</code> turns notifications on, and one without <code>filter</code> removes the filter. If you omit this field, the stored policy doesn't change.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAssociationInput) -> dict:
    out: dict = {}
    import capo_devops_agent.types.service_configuration

    out["configuration"] = capo_devops_agent.types.service_configuration.serialize_json(
        value["configuration"]
    )
    if "capabilities" in value:
        import capo_devops_agent.types.association_capabilities

        out["capabilities"] = (
            capo_devops_agent.types.association_capabilities.serialize_json(
                value["capabilities"]
            )
        )
    if "notification_policy" in value:
        import capo_devops_agent.types.notification_policy

        out["notificationPolicy"] = (
            capo_devops_agent.types.notification_policy.serialize_json(
                value["notification_policy"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateAssociationInput:
    out: UpdateAssociationInput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("associationId") is not None:
        out["association_id"] = data["associationId"]
    else:
        out["association_id"] = ""
    if data.get("configuration") is not None:
        import capo_devops_agent.types.service_configuration

        out["configuration"] = (
            capo_devops_agent.types.service_configuration.deserialize_json(
                data["configuration"]
            )
        )
    else:
        out["configuration"] = {"$unknown": {"name": ""}}
    if data.get("capabilities") is not None:
        import capo_devops_agent.types.association_capabilities

        out["capabilities"] = (
            capo_devops_agent.types.association_capabilities.deserialize_json(
                data["capabilities"]
            )
        )
    if data.get("notificationPolicy") is not None:
        import capo_devops_agent.types.notification_policy

        out["notification_policy"] = (
            capo_devops_agent.types.notification_policy.deserialize_json(
                data["notificationPolicy"]
            )
        )
    return out


def redact_sensitive(value: UpdateAssociationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration" in value:
        import capo_devops_agent.types.service_configuration

        out["configuration"] = (
            capo_devops_agent.types.service_configuration.redact_sensitive(
                value["configuration"]
            )
        )
    return out
