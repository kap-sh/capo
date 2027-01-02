"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListFirewallDomainListsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_list_metadata_list
    import capo_route53resolver.types.next_token


class ListFirewallDomainListsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request.</p>"""
    firewall_domain_lists: NotRequired[
        "capo_route53resolver.types.firewall_domain_list_metadata_list.FirewallDomainListMetadataList"
    ]
    """<p>A list of the domain lists that you have defined. </p> <p>This might be a partial list of the domain lists that you've defined. For information, see <code>MaxResults</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFirewallDomainListsResponse:
    out: ListFirewallDomainListsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("FirewallDomainLists") is not None:
        import capo_route53resolver.types.firewall_domain_list_metadata_list

        out["firewall_domain_lists"] = (
            capo_route53resolver.types.firewall_domain_list_metadata_list._deserialize_aws_json_1_1(
                data["FirewallDomainLists"]
            )
        )
    return out
