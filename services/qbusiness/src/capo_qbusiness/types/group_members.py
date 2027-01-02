"""Generated from Smithy shape ``com.amazonaws.qbusiness#GroupMembers``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.member_groups
    import capo_qbusiness.types.member_users
    import capo_qbusiness.types.s3


class GroupMembers(TypedDict, closed=True):
    member_groups: NotRequired["capo_qbusiness.types.member_groups.MemberGroups"]
    """<p>A list of sub groups that belong to a group. For example, the sub groups "Research", "Engineering", and "Sales and Marketing" all belong to the group "Company".</p>"""
    member_users: NotRequired["capo_qbusiness.types.member_users.MemberUsers"]
    """<p>A list of users that belong to a group. For example, a list of interns all belong to the "Interns" group.</p>"""
    s3_path_for_group_members: NotRequired["capo_qbusiness.types.s3.S3"]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupMembers) -> dict:
    out: dict = {}
    if "member_groups" in value:
        import capo_qbusiness.types.member_groups

        out["memberGroups"] = capo_qbusiness.types.member_groups._serialize_json(
            value["member_groups"]
        )
    if "member_users" in value:
        import capo_qbusiness.types.member_users

        out["memberUsers"] = capo_qbusiness.types.member_users._serialize_json(
            value["member_users"]
        )
    if "s3_path_for_group_members" in value:
        import capo_qbusiness.types.s3

        out["s3PathForGroupMembers"] = capo_qbusiness.types.s3._serialize_json(
            value["s3_path_for_group_members"]
        )
    return out
