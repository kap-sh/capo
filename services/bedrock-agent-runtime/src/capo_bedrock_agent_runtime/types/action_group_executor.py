"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ActionGroupExecutor``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.custom_control_method
    import capo_bedrock_agent_runtime.types.lambda_resource_arn

ActionGroupExecutorLambdaMember = TypedDict(
    "ActionGroupExecutorLambdaMember",
    {
        "lambda": "capo_bedrock_agent_runtime.types.lambda_resource_arn.LambdaResourceArn",
    },
    closed=True,
)


class ActionGroupExecutorCustomControlMember(TypedDict, closed=True):
    customControl: (
        "capo_bedrock_agent_runtime.types.custom_control_method.CustomControlMethod"
    )


ActionGroupExecutor: TypeAlias = (
    ActionGroupExecutorLambdaMember
    | ActionGroupExecutorCustomControlMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ActionGroupExecutor) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ActionGroupExecutor: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "lambda" in value:
        return {"lambda": value["lambda"]}
    elif "customControl" in value:
        import capo_bedrock_agent_runtime.types.custom_control_method

        return {
            "customControl": capo_bedrock_agent_runtime.types.custom_control_method._serialize_json(
                value["customControl"]
            )
        }
    else:
        raise SerializationError("ActionGroupExecutor: no variant present")
