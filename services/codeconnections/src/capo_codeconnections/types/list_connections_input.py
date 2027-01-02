"""Generated from Smithy shape ``com.amazonaws.codeconnections#ListConnectionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeconnections.types.host_arn
    import capo_codeconnections.types.max_results
    import capo_codeconnections.types.next_token
    import capo_codeconnections.types.provider_type


class ListConnectionsInput(TypedDict, closed=True):
    host_arn_filter: NotRequired["capo_codeconnections.types.host_arn.HostArn"]
    """<p>Filters the list of connections to those associated with a specified host.</p>"""
    provider_type_filter: NotRequired[
        "capo_codeconnections.types.provider_type.ProviderType"
    ]
    """<p>Filters the list of connections to those associated with a specified provider, such as Bitbucket.</p>"""
    max_results: NotRequired["capo_codeconnections.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_codeconnections.types.next_token.NextToken"]
    """<p>The token that was returned from the previous <code>ListConnections</code> call, which can be used to return the next set of connections in the list.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListConnectionsInput) -> dict:
    out: dict = {}
    if "host_arn_filter" in value:
        out["HostArnFilter"] = value["host_arn_filter"]
    if "provider_type_filter" in value:
        import capo_codeconnections.types.provider_type

        out["ProviderTypeFilter"] = (
            capo_codeconnections.types.provider_type._serialize_aws_json_1_0(
                value["provider_type_filter"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListConnectionsInput) -> dict:
    out: dict = {}
    if "host_arn_filter" in value:
        out["HostArnFilter"] = value["host_arn_filter"]
    if "provider_type_filter" in value:
        import capo_codeconnections.types.provider_type

        out["ProviderTypeFilter"] = (
            capo_codeconnections.types.provider_type._serialize_cbor(
                value["provider_type_filter"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
