"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.source


class UpdateFlowSourceResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p>The ARN of the flow that you updated.</p>"""
    source: NotRequired["capo_mediaconnect.types.source.Source"]
    """<p>The details of the sources that are assigned to the flow. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateFlowSourceResponse:
    out: UpdateFlowSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("source") is not None:
        import capo_mediaconnect.types.source

        out["source"] = capo_mediaconnect.types.source._deserialize_json(data["source"])
    return out
