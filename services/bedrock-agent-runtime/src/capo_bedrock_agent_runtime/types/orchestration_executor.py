"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#OrchestrationExecutor``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.lambda_arn

OrchestrationExecutorLambdaMember = TypedDict(
    "OrchestrationExecutorLambdaMember",
    {
        "lambda": "capo_bedrock_agent_runtime.types.lambda_arn.LambdaArn",
    },
    closed=True,
)

OrchestrationExecutor: TypeAlias = (
    OrchestrationExecutorLambdaMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OrchestrationExecutor) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OrchestrationExecutor: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "lambda" in value:
        return {"lambda": value["lambda"]}
    else:
        raise SerializationError("OrchestrationExecutor: no variant present")
