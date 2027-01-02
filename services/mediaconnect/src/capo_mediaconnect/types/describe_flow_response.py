"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.flow
    import capo_mediaconnect.types.messages


class DescribeFlowResponse(TypedDict, closed=True):
    flow: NotRequired["capo_mediaconnect.types.flow.Flow"]
    """<p>The flow that you requested a description of. </p>"""
    messages: NotRequired["capo_mediaconnect.types.messages.Messages"]
    """<p> Any errors that apply currently to the flow. If there are no errors, MediaConnect will not include this field in the response. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFlowResponse:
    out: DescribeFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("flow") is not None:
        import capo_mediaconnect.types.flow

        out["flow"] = capo_mediaconnect.types.flow._deserialize_json(data["flow"])
    if data.get("messages") is not None:
        import capo_mediaconnect.types.messages

        out["messages"] = capo_mediaconnect.types.messages._deserialize_json(
            data["messages"]
        )
    return out
