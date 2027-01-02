"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAgentRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.agent_description
    import capo_quicksight.types.agent_id
    import capo_quicksight.types.agent_lifecycle
    import capo_quicksight.types.agent_name
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.create_agent_request_action_connectors_list
    import capo_quicksight.types.create_agent_request_spaces_list
    import capo_quicksight.types.custom_prompt_input
    import capo_quicksight.types.icon_id
    import capo_quicksight.types.starter_prompt_list
    import capo_quicksight.types.welcome_message


class CreateAgentRequest(TypedDict, closed=True):
    spaces: NotRequired[
        "capo_quicksight.types.create_agent_request_spaces_list.CreateAgentRequestSpacesList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the spaces to attach to the agent.</p>"""
    action_connectors: NotRequired[
        "capo_quicksight.types.create_agent_request_action_connectors_list.CreateAgentRequestActionConnectorsList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the action connectors to attach to the agent.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the agent.</p>"""
    agent_id: "capo_quicksight.types.agent_id.AgentId"
    """<p>A unique identifier for the agent.</p>"""
    name: "capo_quicksight.types.agent_name.AgentName"
    """<p>The name of the agent.</p>"""
    description: NotRequired["capo_quicksight.types.agent_description.AgentDescription"]
    """<p>A description of the agent.</p>"""
    icon_id: NotRequired["capo_quicksight.types.icon_id.IconId"]
    """<p>The icon identifier for the agent.</p>"""
    starter_prompts: NotRequired[
        "capo_quicksight.types.starter_prompt_list.StarterPromptList"
    ]
    """<p>A list of starter prompts that are displayed to users when they begin interacting with the agent.</p>"""
    welcome_message: NotRequired["capo_quicksight.types.welcome_message.WelcomeMessage"]
    """<p>The welcome message that is displayed when a user starts a conversation with the agent.</p>"""
    agent_lifecycle: NotRequired["capo_quicksight.types.agent_lifecycle.AgentLifecycle"]
    """<p>The lifecycle state of the agent. Valid values are <code>PREVIEW</code> and <code>PUBLISHED</code>.</p>"""
    custom_prompt_input: NotRequired[
        "capo_quicksight.types.custom_prompt_input.CustomPromptInput"
    ]
    """<p>The custom prompt configuration for the agent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAgentRequest) -> dict:
    out: dict = {}
    if "spaces" in value:
        import capo_quicksight.types.create_agent_request_spaces_list

        out["Spaces"] = (
            capo_quicksight.types.create_agent_request_spaces_list._serialize_json(
                value["spaces"]
            )
        )
    if "action_connectors" in value:
        import capo_quicksight.types.create_agent_request_action_connectors_list

        out["ActionConnectors"] = (
            capo_quicksight.types.create_agent_request_action_connectors_list._serialize_json(
                value["action_connectors"]
            )
        )
    out["AgentId"] = value["agent_id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "icon_id" in value:
        out["IconId"] = value["icon_id"]
    if "starter_prompts" in value:
        import capo_quicksight.types.starter_prompt_list

        out["StarterPrompts"] = (
            capo_quicksight.types.starter_prompt_list._serialize_json(
                value["starter_prompts"]
            )
        )
    if "welcome_message" in value:
        out["WelcomeMessage"] = value["welcome_message"]
    if "agent_lifecycle" in value:
        import capo_quicksight.types.agent_lifecycle

        out["AgentLifecycle"] = capo_quicksight.types.agent_lifecycle._serialize_json(
            value["agent_lifecycle"]
        )
    if "custom_prompt_input" in value:
        import capo_quicksight.types.custom_prompt_input

        out["CustomPromptInput"] = (
            capo_quicksight.types.custom_prompt_input._serialize_json(
                value["custom_prompt_input"]
            )
        )
    return out


def _redact_sensitive(value: CreateAgentRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "starter_prompts" in value:
        out["starter_prompts"] = "*** Sensitive Data Redacted ***"
    if "welcome_message" in value:
        out["welcome_message"] = "*** Sensitive Data Redacted ***"
    if "custom_prompt_input" in value:
        out["custom_prompt_input"] = "*** Sensitive Data Redacted ***"
    return out
