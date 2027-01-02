"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#StartHumanLoopResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.human_loop_arn


class StartHumanLoopResponse(TypedDict, closed=True):
    human_loop_arn: NotRequired[
        "capo_sagemaker_a2i_runtime.types.human_loop_arn.HumanLoopArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the human loop.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartHumanLoopResponse:
    out: StartHumanLoopResponse = {}  # type: ignore[typeddict-item]
    if data.get("HumanLoopArn") is not None:
        out["human_loop_arn"] = data["HumanLoopArn"]
    return out
