"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListProgramManagementAccountsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id_list
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.list_program_management_accounts_sort_base
    import capo_partnercentral_channel.types.next_token
    import capo_partnercentral_channel.types.program_list
    import capo_partnercentral_channel.types.program_management_account_display_name_list
    import capo_partnercentral_channel.types.program_management_account_status_list
    import capo_partnercentral_channel.types.program_management_account_type


class ListProgramManagementAccountsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier to filter accounts.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call.</p>"""
    display_names: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_display_name_list.ProgramManagementAccountDisplayNameList"
    ]
    """<p>Filter by display names.</p>"""
    programs: NotRequired["capo_partnercentral_channel.types.program_list.ProgramList"]
    """<p>Filter by program types.</p>"""
    account_ids: NotRequired[
        "capo_partnercentral_channel.types.account_id_list.AccountIdList"
    ]
    """<p>Filter by AWS account IDs.</p>"""
    statuses: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_status_list.ProgramManagementAccountStatusList"
    ]
    """<p>Filter by program management account statuses.</p>"""
    sort: NotRequired[
        "capo_partnercentral_channel.types.list_program_management_accounts_sort_base.ListProgramManagementAccountsSortBase"
    ]
    """<p>Sorting options for the results.</p>"""
    next_token: NotRequired["capo_partnercentral_channel.types.next_token.NextToken"]
    """<p>Token for retrieving the next page of results.</p>"""
    type: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_type.ProgramManagementAccountType"
    ]
    """<p>Filter by program management account type.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListProgramManagementAccountsRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "display_names" in value:
        import capo_partnercentral_channel.types.program_management_account_display_name_list

        out["displayNames"] = (
            capo_partnercentral_channel.types.program_management_account_display_name_list._serialize_aws_json_1_0(
                value["display_names"]
            )
        )
    if "programs" in value:
        import capo_partnercentral_channel.types.program_list

        out["programs"] = (
            capo_partnercentral_channel.types.program_list._serialize_aws_json_1_0(
                value["programs"]
            )
        )
    if "account_ids" in value:
        import capo_partnercentral_channel.types.account_id_list

        out["accountIds"] = (
            capo_partnercentral_channel.types.account_id_list._serialize_aws_json_1_0(
                value["account_ids"]
            )
        )
    if "statuses" in value:
        import capo_partnercentral_channel.types.program_management_account_status_list

        out["statuses"] = (
            capo_partnercentral_channel.types.program_management_account_status_list._serialize_aws_json_1_0(
                value["statuses"]
            )
        )
    if "sort" in value:
        import capo_partnercentral_channel.types.list_program_management_accounts_sort_base

        out["sort"] = (
            capo_partnercentral_channel.types.list_program_management_accounts_sort_base._serialize_aws_json_1_0(
                value["sort"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "type" in value:
        import capo_partnercentral_channel.types.program_management_account_type

        out["type"] = (
            capo_partnercentral_channel.types.program_management_account_type._serialize_aws_json_1_0(
                value["type"]
            )
        )
    return out
