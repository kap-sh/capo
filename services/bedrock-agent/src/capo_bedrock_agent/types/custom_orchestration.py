"""Generated from Smithy shape ``com.amazonaws.bedrockagent#CustomOrchestration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.orchestration_executor


class CustomOrchestration(TypedDict, closed=True):
    executor: NotRequired[
        "capo_bedrock_agent.types.orchestration_executor.OrchestrationExecutor"
    ]
    """<p> The structure of the executor invoking the actions in custom orchestration. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomOrchestration) -> dict:
    out: dict = {}
    if "executor" in value:
        import capo_bedrock_agent.types.orchestration_executor

        out["executor"] = (
            capo_bedrock_agent.types.orchestration_executor._serialize_json(
                value["executor"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CustomOrchestration:
    out: CustomOrchestration = {}  # type: ignore[typeddict-item]
    if data.get("executor") is not None:
        import capo_bedrock_agent.types.orchestration_executor

        out["executor"] = (
            capo_bedrock_agent.types.orchestration_executor._deserialize_json(
                data["executor"]
            )
        )
    return out
