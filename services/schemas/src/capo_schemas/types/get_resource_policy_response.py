"""Generated from Smithy shape ``com.amazonaws.schemas#GetResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.synthesized_json__string


class GetResourcePolicyResponse(TypedDict, closed=True):
    policy: NotRequired[
        "capo_schemas.types.synthesized_json__string.SynthesizedJson__string"
    ]
    """<p>The resource-based policy.</p>"""
    revision_id: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The revision ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePolicyResponse:
    out: GetResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    if data.get("RevisionId") is not None:
        out["revision_id"] = data["RevisionId"]
    return out
