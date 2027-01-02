"""Generated from Smithy shape ``com.amazonaws.managedblockchain#VoteSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.network_member_name_string
    import capo_managedblockchain.types.resource_id_string
    import capo_managedblockchain.types.vote_value


class VoteSummary(TypedDict, closed=True):
    vote: NotRequired["capo_managedblockchain.types.vote_value.VoteValue"]
    """<p> The vote value, either <code>YES</code> or <code>NO</code>. </p>"""
    member_name: NotRequired[
        "capo_managedblockchain.types.network_member_name_string.NetworkMemberNameString"
    ]
    """<p> The name of the member that cast the vote. </p>"""
    member_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p> The unique identifier of the member that cast the vote. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VoteSummary:
    out: VoteSummary = {}  # type: ignore[typeddict-item]
    if data.get("Vote") is not None:
        import capo_managedblockchain.types.vote_value

        out["vote"] = capo_managedblockchain.types.vote_value._deserialize_json(
            data["Vote"]
        )
    if data.get("MemberName") is not None:
        out["member_name"] = data["MemberName"]
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    return out
