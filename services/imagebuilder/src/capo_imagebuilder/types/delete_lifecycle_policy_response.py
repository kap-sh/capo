"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_arn


class DeleteLifecyclePolicyResponse(TypedDict, closed=True):
    lifecycle_policy_arn: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_arn.LifecyclePolicyArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the lifecycle policy that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteLifecyclePolicyResponse:
    out: DeleteLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecyclePolicyArn") is not None:
        out["lifecycle_policy_arn"] = data["lifecyclePolicyArn"]
    return out
