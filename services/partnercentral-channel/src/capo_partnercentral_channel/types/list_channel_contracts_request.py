"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelContractsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_status_filter_list
    import capo_partnercentral_channel.types.channel_contract_type
    import capo_partnercentral_channel.types.list_channel_contracts_type_filters
    import capo_partnercentral_channel.types.list_channel_contracts_type_sort
    import capo_partnercentral_channel.types.next_token


class ListChannelContractsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier to filter channel contracts.</p>"""
    contract_type: (
        "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType"
    )
    """<p>Filter results by contract type.</p>"""
    statuses: NotRequired[
        "capo_partnercentral_channel.types.channel_contract_status_filter_list.ChannelContractStatusFilterList"
    ]
    """<p>Filter results by channel contract status.</p>"""
    contract_type_filters: NotRequired[
        "capo_partnercentral_channel.types.list_channel_contracts_type_filters.ListChannelContractsTypeFilters"
    ]
    """<p>Type-specific filters for channel contracts.</p>"""
    contract_type_sort: NotRequired[
        "capo_partnercentral_channel.types.list_channel_contracts_type_sort.ListChannelContractsTypeSort"
    ]
    """<p>Type-specific sorting options for channel contracts.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_partnercentral_channel.types.next_token.NextToken"]
    """<p>Token for retrieving the next page of results.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListChannelContractsRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.channel_contract_type

    out["contractType"] = (
        capo_partnercentral_channel.types.channel_contract_type._serialize_aws_json_1_0(
            value["contract_type"]
        )
    )
    if "statuses" in value:
        import capo_partnercentral_channel.types.channel_contract_status_filter_list

        out["statuses"] = (
            capo_partnercentral_channel.types.channel_contract_status_filter_list._serialize_aws_json_1_0(
                value["statuses"]
            )
        )
    if "contract_type_filters" in value:
        import capo_partnercentral_channel.types.list_channel_contracts_type_filters

        out["contractTypeFilters"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_filters._serialize_aws_json_1_0(
                value["contract_type_filters"]
            )
        )
    if "contract_type_sort" in value:
        import capo_partnercentral_channel.types.list_channel_contracts_type_sort

        out["contractTypeSort"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_sort._serialize_aws_json_1_0(
                value["contract_type_sort"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def _redact_sensitive(value: ListChannelContractsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "contract_type_filters" in value:
        import capo_partnercentral_channel.types.list_channel_contracts_type_filters

        out["contract_type_filters"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_filters._redact_sensitive(
                value["contract_type_filters"]
            )
        )
    return out
