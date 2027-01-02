"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListProgramManagementAccountsSortBase``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.list_program_management_accounts_sort_name
    import capo_partnercentral_channel.types.sort_order


class ListProgramManagementAccountsSortBase(TypedDict, closed=True):
    sort_order: "capo_partnercentral_channel.types.sort_order.SortOrder"
    """<p>The sort order (ascending or descending).</p>"""
    sort_by: "capo_partnercentral_channel.types.list_program_management_accounts_sort_name.ListProgramManagementAccountsSortName"
    """<p>The field to sort by.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListProgramManagementAccountsSortBase) -> dict:
    out: dict = {}
    import capo_partnercentral_channel.types.sort_order

    out["sortOrder"] = (
        capo_partnercentral_channel.types.sort_order._serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    import capo_partnercentral_channel.types.list_program_management_accounts_sort_name

    out["sortBy"] = (
        capo_partnercentral_channel.types.list_program_management_accounts_sort_name._serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    return out
