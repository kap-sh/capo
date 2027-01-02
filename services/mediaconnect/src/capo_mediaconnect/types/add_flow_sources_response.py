"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddFlowSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_source


class AddFlowSourcesResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that these sources were added to.</p>"""
    sources: NotRequired["capo_mediaconnect.types.__list_of_source.__listOfSource"]
    """<p> The details of the newly added sources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddFlowSourcesResponse:
    out: AddFlowSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("sources") is not None:
        import capo_mediaconnect.types.__list_of_source

        out["sources"] = capo_mediaconnect.types.__list_of_source._deserialize_json(
            data["sources"]
        )
    return out
