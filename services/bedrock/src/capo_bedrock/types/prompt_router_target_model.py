"""Generated from Smithy shape ``com.amazonaws.bedrock#PromptRouterTargetModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.prompt_router_target_model_arn


class PromptRouterTargetModel(TypedDict, closed=True):
    model_arn: NotRequired[
        "capo_bedrock.types.prompt_router_target_model_arn.PromptRouterTargetModelArn"
    ]
    """<p>The target model's ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PromptRouterTargetModel) -> dict:
    out: dict = {}
    if "model_arn" in value:
        out["modelArn"] = value["model_arn"]
    return out


def _deserialize_json(data: dict) -> PromptRouterTargetModel:
    out: PromptRouterTargetModel = {}  # type: ignore[typeddict-item]
    if data.get("modelArn") is not None:
        out["model_arn"] = data["modelArn"]
    return out
