"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityOutboundSigners``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_jwt_outbound_signer_list_type
    import capo_iam.types.workload_identity_signer_uri_type
    import capo_iam.types.workload_identity_x509_outbound_signer_list_type


class WorkloadIdentityOutboundSigners(TypedDict, closed=True):
    x509: NotRequired[
        "capo_iam.types.workload_identity_x509_outbound_signer_list_type.workloadIdentityX509OutboundSignerListType"
    ]
    """<p>The provider's X.509 outbound signers. The list is empty until a certificate authority is attached.</p>"""
    jwt: NotRequired[
        "capo_iam.types.workload_identity_jwt_outbound_signer_list_type.workloadIdentityJwtOutboundSignerListType"
    ]
    """<p>The provider's JSON Web Token (JWT) outbound signers, one for each supported signing algorithm, created with the provider.</p>"""
    oidc_issuer_uri: NotRequired[
        "capo_iam.types.workload_identity_signer_uri_type.workloadIdentitySignerUriType"
    ]
    """<p>The issuer URI of the provider. It matches the <code>iss</code> claim of the JWT SPIFFE Verifiable Identity Document (SVID) credentials that the provider issues, and it is the OpenID Connect (OIDC) discovery root for the provider's JSON Web Key Set (JWKS).</p>"""
    bundle_endpoint_url: NotRequired[
        "capo_iam.types.workload_identity_signer_uri_type.workloadIdentitySignerUriType"
    ]
    """<p>The SPIFFE trust bundle endpoint for the provider's trust domain.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityOutboundSigners, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "x509" in value:
        import capo_iam.types.workload_identity_x509_outbound_signer_list_type

        capo_iam.types.workload_identity_x509_outbound_signer_list_type.serialize_query(
            value["x509"], pairs, f"{key_prefix}X509"
        )
    if "jwt" in value:
        import capo_iam.types.workload_identity_jwt_outbound_signer_list_type

        capo_iam.types.workload_identity_jwt_outbound_signer_list_type.serialize_query(
            value["jwt"], pairs, f"{key_prefix}Jwt"
        )
    if "oidc_issuer_uri" in value:
        pairs.append((f"{key_prefix}OidcIssuerUri", str(value["oidc_issuer_uri"])))
    if "bundle_endpoint_url" in value:
        pairs.append(
            (f"{key_prefix}BundleEndpointUrl", str(value["bundle_endpoint_url"]))
        )


def deserialize_query(el: Element) -> WorkloadIdentityOutboundSigners:
    out: WorkloadIdentityOutboundSigners = {}  # type: ignore[typeddict-item]
    child_x509 = el.find("X509")
    if child_x509 is not None:
        import capo_iam.types.workload_identity_x509_outbound_signer_list_type

        out["x509"] = (
            capo_iam.types.workload_identity_x509_outbound_signer_list_type.deserialize_query(
                child_x509
            )
        )
    child_jwt = el.find("Jwt")
    if child_jwt is not None:
        import capo_iam.types.workload_identity_jwt_outbound_signer_list_type

        out["jwt"] = (
            capo_iam.types.workload_identity_jwt_outbound_signer_list_type.deserialize_query(
                child_jwt
            )
        )
    child_oidc_issuer_uri = el.find("OidcIssuerUri")
    if child_oidc_issuer_uri is not None:
        out["oidc_issuer_uri"] = str(child_oidc_issuer_uri.text or "")
    child_bundle_endpoint_url = el.find("BundleEndpointUrl")
    if child_bundle_endpoint_url is not None:
        out["bundle_endpoint_url"] = str(child_bundle_endpoint_url.text or "")
    return out
