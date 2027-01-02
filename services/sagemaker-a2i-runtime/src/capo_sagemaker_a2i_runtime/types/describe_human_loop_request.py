"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#DescribeHumanLoopRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.human_loop_name


class DescribeHumanLoopRequest(TypedDict, closed=True):
    human_loop_name: "capo_sagemaker_a2i_runtime.types.human_loop_name.HumanLoopName"
    """<p>The name of the human loop that you want information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeHumanLoopRequest) -> dict:
    out: dict = {}
    return out
