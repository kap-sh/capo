"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpcEndpointServicesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.service_detail_set
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list


class DescribeVpcEndpointServicesResult(TypedDict, closed=True):
    service_names: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The supported services.</p>"""
    service_details: NotRequired["capo_ec2.types.service_detail_set.ServiceDetailSet"]
    """<p>Information about the service.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpcEndpointServicesResult:
    out: DescribeVpcEndpointServicesResult = {}  # type: ignore[typeddict-item]
    child_service_names = el.find("serviceNameSet")
    if child_service_names is not None:
        import capo_ec2.types.value_string_list

        out["service_names"] = capo_ec2.types.value_string_list._deserialize_ec2_query(
            child_service_names
        )
    child_service_details = el.find("serviceDetailSet")
    if child_service_details is not None:
        import capo_ec2.types.service_detail_set

        out["service_details"] = (
            capo_ec2.types.service_detail_set._deserialize_ec2_query(
                child_service_details
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
