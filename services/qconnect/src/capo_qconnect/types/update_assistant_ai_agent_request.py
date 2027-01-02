"""Generated from Smithy shape ``com.amazonaws.qconnect#UpdateAssistantAIAgentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_agent_configuration_data
    import capo_qconnect.types.ai_agent_type
    import capo_qconnect.types.non_empty_string
    import capo_qconnect.types.uuid_or_arn


class UpdateAssistantAIAgentRequest(TypedDict, closed=True):
    assistant_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the Amazon Q in Connect assistant. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""
    ai_agent_type: "capo_qconnect.types.ai_agent_type.AIAgentType"
    """<p>The type of the AI Agent being updated for use by default on the Amazon Q in Connect Assistant.</p>"""
    configuration: (
        "capo_qconnect.types.ai_agent_configuration_data.AIAgentConfigurationData"
    )
    """<p>The configuration of the AI Agent being updated for use by default on the Amazon Q in Connect Assistant.</p>"""
    orchestrator_use_case: NotRequired[
        "capo_qconnect.types.non_empty_string.NonEmptyString"
    ]
    """<p>The orchestrator use case for the AI Agent being added.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAssistantAIAgentRequest) -> dict:
    out: dict = {}
    out["aiAgentType"] = value["ai_agent_type"]
    import capo_qconnect.types.ai_agent_configuration_data

    out["configuration"] = (
        capo_qconnect.types.ai_agent_configuration_data._serialize_json(
            value["configuration"]
        )
    )
    if "orchestrator_use_case" in value:
        out["orchestratorUseCase"] = value["orchestrator_use_case"]
    return out
