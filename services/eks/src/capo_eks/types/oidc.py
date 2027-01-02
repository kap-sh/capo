"""Generated from Smithy shape ``com.amazonaws.eks#OIDC``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class OIDC(TypedDict, closed=True):
    issuer: NotRequired["capo_eks.types.string.String"]
    """<p>The issuer URL for the OIDC identity provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OIDC:
    out: OIDC = {}  # type: ignore[typeddict-item]
    if data.get("issuer") is not None:
        out["issuer"] = data["issuer"]
    return out
