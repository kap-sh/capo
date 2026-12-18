"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateFolderMembershipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.member_type
    import capo_quicksight.types.restrictive_resource_id


class CreateFolderMembershipRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID for the Amazon Web Services account that contains the folder.</p>"""
    folder_id: "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    """<p>The ID of the folder.</p>"""
    member_id: "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    """<p>The ID of the asset that you want to add to the folder.</p>"""
    member_type: "capo_quicksight.types.member_type.MemberType"
    """<p>The member type of the asset that you want to add to a folder.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateFolderMembershipRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CreateFolderMembershipRequest:
    out: CreateFolderMembershipRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("FolderId") is not None:
        out["folder_id"] = data["FolderId"]
    else:
        out["folder_id"] = ""
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    else:
        out["member_id"] = ""
    if data.get("MemberType") is not None:
        import capo_quicksight.types.member_type

        out["member_type"] = capo_quicksight.types.member_type.deserialize_json(
            data["MemberType"]
        )
    else:
        import typing

        out["member_type"] = typing.cast(
            "capo_quicksight.types.member_type.MemberType", ""
        )
    return out
