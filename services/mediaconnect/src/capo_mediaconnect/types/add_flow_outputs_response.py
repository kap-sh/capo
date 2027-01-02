"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddFlowOutputsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_output


class AddFlowOutputsResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that these outputs were added to.</p>"""
    outputs: NotRequired["capo_mediaconnect.types.__list_of_output.__listOfOutput"]
    """<p> The details of the newly added outputs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddFlowOutputsResponse:
    out: AddFlowOutputsResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("outputs") is not None:
        import capo_mediaconnect.types.__list_of_output

        out["outputs"] = capo_mediaconnect.types.__list_of_output._deserialize_json(
            data["outputs"]
        )
    return out
