"""Generated from Smithy shape ``com.amazonaws.route53domains#FilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.list_domains_attribute_name
    import capo_route_53_domains.types.operator
    import capo_route_53_domains.types.values


class FilterCondition(TypedDict, closed=True):
    name: "capo_route_53_domains.types.list_domains_attribute_name.ListDomainsAttributeName"
    """<p>Name of the field which should be used for filtering the list of domains.</p>"""
    operator: "capo_route_53_domains.types.operator.Operator"
    """<p>The operator values for filtering domain names. The values can be:</p> <ul> <li> <p> <code>LE</code>: Less than, or equal to</p> </li> <li> <p> <code>GE</code>: Greater than, or equal to</p> </li> <li> <p> <code>BEGINS_WITH</code>: Begins with</p> </li> </ul>"""
    values: "capo_route_53_domains.types.values.Values"
    """<p> An array of strings presenting values to compare. Only 1 item in the list is currently supported.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterCondition) -> dict:
    out: dict = {}
    import capo_route_53_domains.types.list_domains_attribute_name

    out["Name"] = (
        capo_route_53_domains.types.list_domains_attribute_name._serialize_aws_json_1_1(
            value["name"]
        )
    )
    import capo_route_53_domains.types.operator

    out["Operator"] = capo_route_53_domains.types.operator._serialize_aws_json_1_1(
        value["operator"]
    )
    import capo_route_53_domains.types.values

    out["Values"] = capo_route_53_domains.types.values._serialize_aws_json_1_1(
        value["values"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterCondition) -> dict:
    out: dict = {}
    import capo_route_53_domains.types.list_domains_attribute_name

    out["Name"] = (
        capo_route_53_domains.types.list_domains_attribute_name._serialize_cbor(
            value["name"]
        )
    )
    import capo_route_53_domains.types.operator

    out["Operator"] = capo_route_53_domains.types.operator._serialize_cbor(
        value["operator"]
    )
    import capo_route_53_domains.types.values

    out["Values"] = capo_route_53_domains.types.values._serialize_cbor(value["values"])
    return out
