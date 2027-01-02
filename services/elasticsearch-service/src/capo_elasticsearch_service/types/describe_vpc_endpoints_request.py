"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeVpcEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint_id_list


class DescribeVpcEndpointsRequest(TypedDict, closed=True):
    vpc_endpoint_ids: (
        "capo_elasticsearch_service.types.vpc_endpoint_id_list.VpcEndpointIdList"
    )
    """<p>The unique identifiers of the endpoints to get information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeVpcEndpointsRequest) -> dict:
    out: dict = {}
    import capo_elasticsearch_service.types.vpc_endpoint_id_list

    out["VpcEndpointIds"] = (
        capo_elasticsearch_service.types.vpc_endpoint_id_list._serialize_json(
            value["vpc_endpoint_ids"]
        )
    )
    return out
