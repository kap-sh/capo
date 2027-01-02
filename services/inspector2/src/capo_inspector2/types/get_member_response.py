"""Generated from Smithy shape ``com.amazonaws.inspector2#GetMemberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.member


class GetMemberResponse(TypedDict, closed=True):
    member: NotRequired["capo_inspector2.types.member.Member"]
    """<p>Details of the retrieved member account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMemberResponse:
    out: GetMemberResponse = {}  # type: ignore[typeddict-item]
    if data.get("member") is not None:
        import capo_inspector2.types.member

        out["member"] = capo_inspector2.types.member._deserialize_json(data["member"])
    return out
