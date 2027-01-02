"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.string


class GetPolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The JSON representation of the permission policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPolicyResponse:
    out: GetPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
