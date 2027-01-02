"""Generated from Smithy shape ``com.amazonaws.eks#License``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class License(TypedDict, closed=True):
    id: NotRequired["capo_eks.types.string.String"]
    """<p>An id associated with an EKS Anywhere subscription license.</p>"""
    token: NotRequired["capo_eks.types.string.String"]
    """<p>An optional license token that can be used for extended support verification.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> License:
    out: License = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("token") is not None:
        out["token"] = data["token"]
    return out
