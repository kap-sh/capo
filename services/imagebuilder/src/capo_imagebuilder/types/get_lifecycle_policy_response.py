"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy


class GetLifecyclePolicyResponse(TypedDict, closed=True):
    lifecycle_policy: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy.LifecyclePolicy"
    ]
    """<p>The details of the lifecycle policy that the request retrieved.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLifecyclePolicyResponse:
    out: GetLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecyclePolicy") is not None:
        import capo_imagebuilder.types.lifecycle_policy

        out["lifecycle_policy"] = (
            capo_imagebuilder.types.lifecycle_policy._deserialize_json(
                data["lifecyclePolicy"]
            )
        )
    return out
