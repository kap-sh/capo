"""Generated from Smithy shape ``com.amazonaws.osis#ServiceVpcEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.string
    import capo_osis.types.vpc_endpoint_service_name


class ServiceVpcEndpoint(TypedDict, closed=True):
    service_name: NotRequired[
        "capo_osis.types.vpc_endpoint_service_name.VpcEndpointServiceName"
    ]
    """<p>The name of the service for which a VPC endpoint was created.</p>"""
    vpc_endpoint_id: NotRequired["capo_osis.types.string.String"]
    """<p>The unique identifier of the VPC endpoint that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceVpcEndpoint:
    out: ServiceVpcEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("ServiceName") is not None:
        import capo_osis.types.vpc_endpoint_service_name

        out["service_name"] = (
            capo_osis.types.vpc_endpoint_service_name._deserialize_json(
                data["ServiceName"]
            )
        )
    if data.get("VpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["VpcEndpointId"]
    return out
