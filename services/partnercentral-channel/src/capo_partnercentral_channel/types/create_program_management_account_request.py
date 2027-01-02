"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CreateProgramManagementAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.client_token
    import capo_partnercentral_channel.types.program
    import capo_partnercentral_channel.types.program_management_account_display_name
    import capo_partnercentral_channel.types.program_management_account_type
    import capo_partnercentral_channel.types.tag_list


class CreateProgramManagementAccountRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier for the program management account.</p>"""
    program: "capo_partnercentral_channel.types.program.Program"
    """<p>The program type for the management account.</p>"""
    display_name: "capo_partnercentral_channel.types.program_management_account_display_name.ProgramManagementAccountDisplayName"
    """<p>A human-readable name for the program management account.</p>"""
    account_id: "capo_partnercentral_channel.types.account_id.AccountId"
    """<p>The AWS account ID to associate with the program management account.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_channel.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""
    tags: NotRequired["capo_partnercentral_channel.types.tag_list.TagList"]
    """<p>Key-value pairs to associate with the program management account.</p>"""
    type: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_type.ProgramManagementAccountType"
    ]
    """<p>The type of the program management account (for example, resale billing transfer, managed services), required for the managed services provider program.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateProgramManagementAccountRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.program

    out["program"] = capo_partnercentral_channel.types.program._serialize_aws_json_1_0(
        value["program"]
    )
    out["displayName"] = value["display_name"]
    out["accountId"] = value["account_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_partnercentral_channel.types.tag_list

        out["tags"] = (
            capo_partnercentral_channel.types.tag_list._serialize_aws_json_1_0(
                value["tags"]
            )
        )
    if "type" in value:
        import capo_partnercentral_channel.types.program_management_account_type

        out["type"] = (
            capo_partnercentral_channel.types.program_management_account_type._serialize_aws_json_1_0(
                value["type"]
            )
        )
    return out
