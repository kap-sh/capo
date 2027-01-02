"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ListIndexesForMembersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.member_index_list


class ListIndexesForMembersOutput(TypedDict, closed=True):
    indexes: NotRequired[
        "capo_resource_explorer_2.types.member_index_list.MemberIndexList"
    ]
    """<p>A structure that contains the details and status of each index.</p>"""
    next_token: NotRequired["str"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. The pagination tokens expire after 24 hours.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIndexesForMembersOutput:
    out: ListIndexesForMembersOutput = {}  # type: ignore[typeddict-item]
    if data.get("Indexes") is not None:
        import capo_resource_explorer_2.types.member_index_list

        out["indexes"] = (
            capo_resource_explorer_2.types.member_index_list._deserialize_json(
                data["Indexes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
