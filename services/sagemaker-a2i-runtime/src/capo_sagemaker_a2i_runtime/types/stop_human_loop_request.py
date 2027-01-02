"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#StopHumanLoopRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.human_loop_name


class StopHumanLoopRequest(TypedDict, closed=True):
    human_loop_name: NotRequired[
        "capo_sagemaker_a2i_runtime.types.human_loop_name.HumanLoopName"
    ]
    """<p>The name of the human loop that you want to stop.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopHumanLoopRequest) -> dict:
    out: dict = {}
    if "human_loop_name" in value:
        out["HumanLoopName"] = value["human_loop_name"]
    return out
