"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ProgramManagementAccountSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.date_time
    import capo_partnercentral_channel.types.program
    import capo_partnercentral_channel.types.program_management_account_display_name
    import capo_partnercentral_channel.types.program_management_account_id
    import capo_partnercentral_channel.types.program_management_account_status
    import capo_partnercentral_channel.types.program_management_account_type
    import capo_partnercentral_channel.types.revision


class ProgramManagementAccountSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_id.ProgramManagementAccountId"
    ]
    """<p>The unique identifier of the program management account.</p>"""
    revision: NotRequired["capo_partnercentral_channel.types.revision.Revision"]
    """<p>The current revision number of the program management account.</p>"""
    catalog: NotRequired["capo_partnercentral_channel.types.catalog.Catalog"]
    """<p>The catalog identifier associated with the account.</p>"""
    program: NotRequired["capo_partnercentral_channel.types.program.Program"]
    """<p>The program type for the management account.</p>"""
    display_name: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_display_name.ProgramManagementAccountDisplayName"
    ]
    """<p>The display name of the program management account.</p>"""
    account_id: NotRequired["capo_partnercentral_channel.types.account_id.AccountId"]
    """<p>The AWS account ID associated with the program management account.</p>"""
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the program management account.</p>"""
    created_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the account was created.</p>"""
    updated_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the account was last updated.</p>"""
    start_date: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The start date of the program management account.</p>"""
    status: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_status.ProgramManagementAccountStatus"
    ]
    """<p>The current status of the program management account.</p>"""
    type: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_type.ProgramManagementAccountType"
    ]
    """<p>The type of the program management account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ProgramManagementAccountSummary:
    out: ProgramManagementAccountSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    if data.get("program") is not None:
        import capo_partnercentral_channel.types.program

        out["program"] = (
            capo_partnercentral_channel.types.program._deserialize_aws_json_1_0(
                data["program"]
            )
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["created_at"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["updated_at"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    if data.get("startDate") is not None:
        import capo_partnercentral_channel.types.date_time

        out["start_date"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["startDate"]
            )
        )
    if data.get("status") is not None:
        import capo_partnercentral_channel.types.program_management_account_status

        out["status"] = (
            capo_partnercentral_channel.types.program_management_account_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("type") is not None:
        import capo_partnercentral_channel.types.program_management_account_type

        out["type"] = (
            capo_partnercentral_channel.types.program_management_account_type._deserialize_aws_json_1_0(
                data["type"]
            )
        )
    return out
