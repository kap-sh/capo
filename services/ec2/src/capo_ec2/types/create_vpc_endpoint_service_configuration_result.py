"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVpcEndpointServiceConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.service_configuration
    import capo_ec2.types.string


class CreateVpcEndpointServiceConfigurationResult(TypedDict, closed=True):
    service_configuration: NotRequired[
        "capo_ec2.types.service_configuration.ServiceConfiguration"
    ]
    """<p>Information about the service configuration.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateVpcEndpointServiceConfigurationResult:
    out: CreateVpcEndpointServiceConfigurationResult = {}  # type: ignore[typeddict-item]
    child_service_configuration = el.find("serviceConfiguration")
    if child_service_configuration is not None:
        import capo_ec2.types.service_configuration

        out["service_configuration"] = (
            capo_ec2.types.service_configuration._deserialize_ec2_query(
                child_service_configuration
            )
        )
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    return out
