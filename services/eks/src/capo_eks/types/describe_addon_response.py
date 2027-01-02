"""Generated from Smithy shape ``com.amazonaws.eks#DescribeAddonResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon


class DescribeAddonResponse(TypedDict, closed=True):
    addon: NotRequired["capo_eks.types.addon.Addon"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAddonResponse:
    out: DescribeAddonResponse = {}  # type: ignore[typeddict-item]
    if data.get("addon") is not None:
        import capo_eks.types.addon

        out["addon"] = capo_eks.types.addon._deserialize_json(data["addon"])
    return out
