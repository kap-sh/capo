"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetContainerRecipePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.resource_policy_document


class GetContainerRecipePolicyResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    policy: NotRequired[
        "capo_imagebuilder.types.resource_policy_document.ResourcePolicyDocument"
    ]
    """<p>The resource policy for the container recipe, as a JSON policy document. If no policy has been applied, the response contains an empty JSON object (<code>{}</code>).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetContainerRecipePolicyResponse:
    out: GetContainerRecipePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
