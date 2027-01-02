"""Generated from Smithy shape ``com.amazonaws.kafka#ListVpcConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_vpc_connection
    import capo_kafka.types.__string


class ListVpcConnectionsResponse(TypedDict, closed=True):
    vpc_connections: NotRequired[
        "capo_kafka.types.__list_of_vpc_connection.__listOfVpcConnection"
    ]
    """<p>List of VPC connections.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The paginated results marker. When the result of a ListClientVpcConnections operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVpcConnectionsResponse:
    out: ListVpcConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcConnections") is not None:
        import capo_kafka.types.__list_of_vpc_connection

        out["vpc_connections"] = (
            capo_kafka.types.__list_of_vpc_connection._deserialize_json(
                data["vpcConnections"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
