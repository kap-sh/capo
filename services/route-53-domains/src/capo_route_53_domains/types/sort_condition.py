"""Generated from Smithy shape ``com.amazonaws.route53domains#SortCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.list_domains_attribute_name
    import capo_route_53_domains.types.sort_order


class SortCondition(TypedDict, closed=True):
    name: "capo_route_53_domains.types.list_domains_attribute_name.ListDomainsAttributeName"
    """<p>Field to be used for sorting the list of domains. It can be either the name or the expiration for a domain. Note that if <code>filterCondition</code> is used in the same <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains__ListDomains.html">ListDomains</a> call, the field used for sorting has to be the same as the field used for filtering.</p>"""
    sort_order: "capo_route_53_domains.types.sort_order.SortOrder"
    """<p>The sort order for a list of domains. Either ascending (ASC) or descending (DES).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortCondition) -> dict:
    out: dict = {}
    import capo_route_53_domains.types.list_domains_attribute_name

    out["Name"] = (
        capo_route_53_domains.types.list_domains_attribute_name._serialize_aws_json_1_1(
            value["name"]
        )
    )
    import capo_route_53_domains.types.sort_order

    out["SortOrder"] = capo_route_53_domains.types.sort_order._serialize_aws_json_1_1(
        value["sort_order"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SortCondition) -> dict:
    out: dict = {}
    import capo_route_53_domains.types.list_domains_attribute_name

    out["Name"] = (
        capo_route_53_domains.types.list_domains_attribute_name._serialize_cbor(
            value["name"]
        )
    )
    import capo_route_53_domains.types.sort_order

    out["SortOrder"] = capo_route_53_domains.types.sort_order._serialize_cbor(
        value["sort_order"]
    )
    return out
