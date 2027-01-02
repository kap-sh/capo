"""Generated from Smithy shape ``com.amazonaws.devopsagent#AgentSpaceConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_arn
    import capo_devops_agent.types.agent_space_name
    import capo_devops_agent.types.agent_space_relationship_type
    import capo_devops_agent.types.description


class AgentSpaceConfiguration(TypedDict, closed=True):
    target_agent_space_arn: "capo_devops_agent.types.agent_space_arn.AgentSpaceArn"
    """The Amazon Resource Name (ARN) of the target AgentSpace resource to associate."""
    relationship_type: "capo_devops_agent.types.agent_space_relationship_type.AgentSpaceRelationshipType"
    """The type of relationship to establish with the target AgentSpace."""
    target_agent_space_name: NotRequired[
        "capo_devops_agent.types.agent_space_name.AgentSpaceName"
    ]
    """The name of the target AgentSpace resource."""
    target_agent_space_description: NotRequired[
        "capo_devops_agent.types.description.Description"
    ]
    """The description of the target AgentSpace resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSpaceConfiguration) -> dict:
    out: dict = {}
    out["targetAgentSpaceArn"] = value["target_agent_space_arn"]
    import capo_devops_agent.types.agent_space_relationship_type

    out["relationshipType"] = (
        capo_devops_agent.types.agent_space_relationship_type._serialize_json(
            value["relationship_type"]
        )
    )
    if "target_agent_space_name" in value:
        out["targetAgentSpaceName"] = value["target_agent_space_name"]
    if "target_agent_space_description" in value:
        out["targetAgentSpaceDescription"] = value["target_agent_space_description"]
    return out


def _deserialize_json(data: dict) -> AgentSpaceConfiguration:
    out: AgentSpaceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("targetAgentSpaceArn") is not None:
        out["target_agent_space_arn"] = data["targetAgentSpaceArn"]
    else:
        out["target_agent_space_arn"] = ""
    if data.get("relationshipType") is not None:
        import capo_devops_agent.types.agent_space_relationship_type

        out["relationship_type"] = (
            capo_devops_agent.types.agent_space_relationship_type._deserialize_json(
                data["relationshipType"]
            )
        )
    else:
        import typing

        out["relationship_type"] = typing.cast(
            "capo_devops_agent.types.agent_space_relationship_type.AgentSpaceRelationshipType",
            "",
        )
    if data.get("targetAgentSpaceName") is not None:
        out["target_agent_space_name"] = data["targetAgentSpaceName"]
    if data.get("targetAgentSpaceDescription") is not None:
        out["target_agent_space_description"] = data["targetAgentSpaceDescription"]
    return out


def _redact_sensitive(value: AgentSpaceConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_agent_space_description" in value:
        out["target_agent_space_description"] = "*** Sensitive Data Redacted ***"
    return out
