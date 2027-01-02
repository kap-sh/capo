"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowOutputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.output


class UpdateFlowOutputResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that is associated with the updated output.</p>"""
    output: NotRequired["capo_mediaconnect.types.output.Output"]
    """<p> The new settings of the output that you updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateFlowOutputResponse:
    out: UpdateFlowOutputResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("output") is not None:
        import capo_mediaconnect.types.output

        out["output"] = capo_mediaconnect.types.output._deserialize_json(data["output"])
    return out
