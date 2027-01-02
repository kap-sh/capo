"""Generated from Smithy shape ``com.amazonaws.opensearch#AuthorizedPrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.principal_type
    import capo_opensearch.types.service_options
    import capo_opensearch.types.string


class AuthorizedPrincipal(TypedDict, closed=True):
    principal_type: NotRequired["capo_opensearch.types.principal_type.PrincipalType"]
    """<p>The type of principal.</p>"""
    principal: NotRequired["capo_opensearch.types.string.String"]
    """<p>The <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html">IAM principal</a> that is allowed access to the domain.</p>"""
    service_options: NotRequired["capo_opensearch.types.service_options.ServiceOptions"]
    """<p>The options for the service, including the supported Regions for the endpoint access.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthorizedPrincipal:
    out: AuthorizedPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalType") is not None:
        import capo_opensearch.types.principal_type

        out["principal_type"] = capo_opensearch.types.principal_type._deserialize_json(
            data["PrincipalType"]
        )
    if data.get("Principal") is not None:
        out["principal"] = data["Principal"]
    if data.get("ServiceOptions") is not None:
        import capo_opensearch.types.service_options

        out["service_options"] = (
            capo_opensearch.types.service_options._deserialize_json(
                data["ServiceOptions"]
            )
        )
    return out
