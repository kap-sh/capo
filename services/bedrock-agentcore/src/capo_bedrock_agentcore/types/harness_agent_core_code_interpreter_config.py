"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessAgentCoreCodeInterpreterConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_code_interpreter_arn


class HarnessAgentCoreCodeInterpreterConfig(TypedDict, closed=True):
    code_interpreter_arn: NotRequired[
        "capo_bedrock_agentcore.types.harness_code_interpreter_arn.HarnessCodeInterpreterArn"
    ]
    """<p>If not populated, the built-in Code Interpreter ARN is used.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessAgentCoreCodeInterpreterConfig) -> dict:
    out: dict = {}
    if "code_interpreter_arn" in value:
        out["codeInterpreterArn"] = value["code_interpreter_arn"]
    return out
