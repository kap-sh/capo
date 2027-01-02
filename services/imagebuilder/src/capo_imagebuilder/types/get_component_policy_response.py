"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetComponentPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.resource_policy_document


class GetComponentPolicyResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    policy: NotRequired[
        "capo_imagebuilder.types.resource_policy_document.ResourcePolicyDocument"
    ]
    """<p>The component policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetComponentPolicyResponse:
    out: GetComponentPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
