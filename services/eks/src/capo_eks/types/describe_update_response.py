"""Generated from Smithy shape ``com.amazonaws.eks#DescribeUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.update


class DescribeUpdateResponse(TypedDict, closed=True):
    update: NotRequired["capo_eks.types.update.Update"]
    """<p>The full description of the specified update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeUpdateResponse:
    out: DescribeUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("update") is not None:
        import capo_eks.types.update

        out["update"] = capo_eks.types.update._deserialize_json(data["update"])
    return out
