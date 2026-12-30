"""Generated from Smithy shape ``com.amazonaws.eks#CreateAddonResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon


class CreateAddonResponse(TypedDict, closed=True):
    addon: NotRequired["capo_eks.types.addon.Addon"]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> CreateAddonResponse:
    out: CreateAddonResponse = {}  # type: ignore[typeddict-item]
    if data.get("addon") is not None:
        import capo_eks.types.addon

        out["addon"] = capo_eks.types.addon.deserialize_json(data["addon"])
    return out
