"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UpdateAssertionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.assertion_text
    import capo_resiliencehubv2.types.uuid


class UpdateAssertionRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    assertion_id: "capo_resiliencehubv2.types.uuid.Uuid"
    """<p>The unique identifier of the assertion to update.</p>"""
    text: NotRequired["capo_resiliencehubv2.types.assertion_text.AssertionText"]
    """<p>The updated text content of the assertion.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAssertionRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    out["assertionId"] = value["assertion_id"]
    if "text" in value:
        out["text"] = value["text"]
    return out
