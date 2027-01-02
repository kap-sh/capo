"""Generated from Smithy shape ``com.amazonaws.quicksight#FolderMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.member_type
    import capo_quicksight.types.restrictive_resource_id


class FolderMember(TypedDict, closed=True):
    member_id: NotRequired[
        "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    ]
    """<p>The ID of an asset in the folder.</p>"""
    member_type: NotRequired["capo_quicksight.types.member_type.MemberType"]
    """<p>The type of asset that it is.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FolderMember:
    out: FolderMember = {}  # type: ignore[typeddict-item]
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    if data.get("MemberType") is not None:
        import capo_quicksight.types.member_type

        out["member_type"] = capo_quicksight.types.member_type._deserialize_json(
            data["MemberType"]
        )
    return out
