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
def serialize_aws_json_1_0(value: ListChannelContractsRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.channel_contract_type

    out["contractType"] = (
        capo_partnercentral_channel.types.channel_contract_type.serialize_aws_json_1_0(
            value["contract_type"]
        )
    )
    if "statuses" in value:
        import capo_partnercentral_channel.types.channel_contract_status_filter_list

        out["statuses"] = (
            capo_partnercentral_channel.types.channel_contract_status_filter_list.serialize_aws_json_1_0(
                value["statuses"]
            )
        )
    if "contract_type_filters" in value:
        import capo_partnercentral_channel.types.list_channel_contracts_type_filters

        out["contractTypeFilters"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_filters.serialize_aws_json_1_0(
                value["contract_type_filters"]
            )
        )
    if "contract_type_sort" in value:
        import capo_partnercentral_channel.types.list_channel_contracts_type_sort

        out["contractTypeSort"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_sort.serialize_aws_json_1_0(
                value["contract_type_sort"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListChannelContractsRequest:
    out: ListChannelContractsRequest = {}  # type: ignore[typeddict-item]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("contractType") is not None:
        import capo_partnercentral_channel.types.channel_contract_type

        out["contract_type"] = (
            capo_partnercentral_channel.types.channel_contract_type.deserialize_aws_json_1_0(
                data["contractType"]
            )
        )
    else:
        import typing

        out["contract_type"] = typing.cast(
            "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
            "",
        )
    if data.get("statuses") is not None:
        import capo_partnercentral_channel.types.channel_contract_status_filter_list

        out["statuses"] = (
            capo_partnercentral_channel.types.channel_contract_status_filter_list.deserialize_aws_json_1_0(
                data["statuses"]
            )
        )
    if data.get("contractTypeFilters") is not None:
        import capo_partnercentral_channel.types.list_channel_contracts_type_filters

        out["contract_type_filters"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_filters.deserialize_aws_json_1_0(
                data["contractTypeFilters"]
            )
        )
    if data.get("contractTypeSort") is not None:
        import capo_partnercentral_channel.types.list_channel_contracts_type_sort

        out["contract_type_sort"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_sort.deserialize_aws_json_1_0(
                data["contractTypeSort"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListChannelContractsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "contract_type_filters" in value:
        import capo_partnercentral_channel.types.list_channel_contracts_type_filters

        out["contract_type_filters"] = (
            capo_partnercentral_channel.types.list_channel_contracts_type_filters.redact_sensitive(
                value["contract_type_filters"]
            )
        )
    return out
