"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteInstanceConnectEndpointResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ec2_instance_connect_endpoint


class DeleteInstanceConnectEndpointResult(TypedDict, closed=True):
    instance_connect_endpoint: NotRequired[
        "capo_ec2.types.ec2_instance_connect_endpoint.Ec2InstanceConnectEndpoint"
    ]
    """<p>Information about the EC2 Instance Connect Endpoint.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteInstanceConnectEndpointResult:
    out: DeleteInstanceConnectEndpointResult = {}  # type: ignore[typeddict-item]
    child_instance_connect_endpoint = el.find("instanceConnectEndpoint")
    if child_instance_connect_endpoint is not None:
        import capo_ec2.types.ec2_instance_connect_endpoint

        out["instance_connect_endpoint"] = (
            capo_ec2.types.ec2_instance_connect_endpoint._deserialize_ec2_query(
                child_instance_connect_endpoint
            )
        )
    return out
