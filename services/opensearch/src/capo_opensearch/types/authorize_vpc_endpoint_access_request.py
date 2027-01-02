"""Generated from Smithy shape ``com.amazonaws.opensearch#AuthorizeVpcEndpointAccessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.aws_account
    import capo_opensearch.types.aws_service_principal
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.service_options


class AuthorizeVpcEndpointAccessRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the OpenSearch Service domain to provide access to.</p>"""
    account: NotRequired["capo_opensearch.types.aws_account.AWSAccount"]
    """<p>The Amazon Web Services account ID to grant access to.</p>"""
    service: NotRequired[
        "capo_opensearch.types.aws_service_principal.AWSServicePrincipal"
    ]
    """<p>The Amazon Web Services service SP to grant access to.</p>"""
    service_options: NotRequired["capo_opensearch.types.service_options.ServiceOptions"]
    """<p>The options for the service, including the supported Regions for the endpoint access.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizeVpcEndpointAccessRequest) -> dict:
    out: dict = {}
    if "account" in value:
        out["Account"] = value["account"]
    if "service" in value:
        import capo_opensearch.types.aws_service_principal

        out["Service"] = capo_opensearch.types.aws_service_principal._serialize_json(
            value["service"]
        )
    if "service_options" in value:
        import capo_opensearch.types.service_options

        out["ServiceOptions"] = capo_opensearch.types.service_options._serialize_json(
            value["service_options"]
        )
    return out
