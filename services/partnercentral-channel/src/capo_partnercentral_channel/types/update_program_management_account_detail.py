"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#UpdateProgramManagementAccountDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.program_management_account_display_name
    import capo_partnercentral_channel.types.program_management_account_id
    import capo_partnercentral_channel.types.revision


class UpdateProgramManagementAccountDetail(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_id.ProgramManagementAccountId"
    ]
    """<p>The unique identifier of the updated program management account.</p>"""
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the updated program management account.</p>"""
    revision: NotRequired["capo_partnercentral_channel.types.revision.Revision"]
    """<p>The new revision number of the program management account.</p>"""
    display_name: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_display_name.ProgramManagementAccountDisplayName"
    ]
    """<p>The updated display name of the program management account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateProgramManagementAccountDetail:
    out: UpdateProgramManagementAccountDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    return out
