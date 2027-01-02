"""Generated from Smithy shape ``com.amazonaws.eks#CreateCapabilityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.capability


class CreateCapabilityResponse(TypedDict, closed=True):
    capability: NotRequired["capo_eks.types.capability.Capability"]
    """<p>An object containing information about the newly created capability, including its name, ARN, status, and configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCapabilityResponse:
    out: CreateCapabilityResponse = {}  # type: ignore[typeddict-item]
    if data.get("capability") is not None:
        import capo_eks.types.capability

        out["capability"] = capo_eks.types.capability._deserialize_json(
            data["capability"]
        )
    return out
