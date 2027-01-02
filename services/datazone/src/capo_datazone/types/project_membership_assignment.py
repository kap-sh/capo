"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectMembershipAssignment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.designation_id
    import capo_datazone.types.member
    import capo_datazone.types.user_designation


class ProjectMembershipAssignment(TypedDict, closed=True):
    member: "capo_datazone.types.member.Member"
    """<p>The details about a project member.</p>"""
    designation: "capo_datazone.types.user_designation.UserDesignation"
    """<p>The designation of the project membership.</p>"""
    user_created_designation_id: NotRequired[
        "capo_datazone.types.designation_id.DesignationId"
    ]
    """<p>The ID of the user-created designation to assign to this member when creating the project. Required when <code>designation</code> is <code>USER_CREATED_DESIGNATION</code>; must not be provided otherwise.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectMembershipAssignment) -> dict:
    out: dict = {}
    import capo_datazone.types.member

    out["member"] = capo_datazone.types.member._serialize_json(value["member"])
    import capo_datazone.types.user_designation

    out["designation"] = capo_datazone.types.user_designation._serialize_json(
        value["designation"]
    )
    if "user_created_designation_id" in value:
        out["userCreatedDesignationId"] = value["user_created_designation_id"]
    return out
