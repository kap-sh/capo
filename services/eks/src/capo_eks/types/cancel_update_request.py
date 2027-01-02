"""Generated from Smithy shape ``com.amazonaws.eks#CancelUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class CancelUpdateRequest(TypedDict, closed=True):
    name: "capo_eks.types.string.String"
    """<p>The name of the Amazon EKS cluster associated with the update.</p>"""
    update_id: "capo_eks.types.string.String"
    """<p>The ID of the update to cancel.</p>"""
    client_request_token: NotRequired["capo_eks.types.string.String"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelUpdateRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    return out
