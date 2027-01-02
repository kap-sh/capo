"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#MutualAuthenticationAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.advertise_trust_store_ca_names_enum
    import capo_elastic_load_balancing_v2.types.client_certificate_identity_filters
    import capo_elastic_load_balancing_v2.types.ignore_client_certificate_expiry
    import capo_elastic_load_balancing_v2.types.mode
    import capo_elastic_load_balancing_v2.types.trust_store_arn
    import capo_elastic_load_balancing_v2.types.trust_store_association_status_enum


class MutualAuthenticationAttributes(TypedDict, closed=True):
    mode: NotRequired["capo_elastic_load_balancing_v2.types.mode.Mode"]
    """<p>The client certificate handling method. The default value is <code>off</code>.</p> <p>[Application Load Balancers] The possible values are <code>off</code>, <code>passthrough</code>, and <code>verify</code>.</p> <p>[Network Load Balancers] The possible values are <code>off</code> and <code>verify</code>.</p>"""
    trust_store_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_arn.TrustStoreArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the trust store.</p>"""
    ignore_client_certificate_expiry: NotRequired[
        "capo_elastic_load_balancing_v2.types.ignore_client_certificate_expiry.IgnoreClientCertificateExpiry"
    ]
    """<p>Indicates whether expired client certificates are ignored.</p>"""
    trust_store_association_status: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_association_status_enum.TrustStoreAssociationStatusEnum"
    ]
    """<p>Indicates a shared trust stores association status.</p>"""
    advertise_trust_store_ca_names: NotRequired[
        "capo_elastic_load_balancing_v2.types.advertise_trust_store_ca_names_enum.AdvertiseTrustStoreCaNamesEnum"
    ]
    """<p>Indicates whether trust store CA certificate names are advertised.</p>"""
    client_certificate_identity_filters: NotRequired[
        "capo_elastic_load_balancing_v2.types.client_certificate_identity_filters.ClientCertificateIdentityFilters"
    ]
    """<p>[Network Load Balancers] The client certificate identity filters. The load balancer admits a connection only if the client certificate matches at least one filter. If you don't specify any filters, the load balancer admits every client certificate that passes trust store validation and revocation checks.</p> <p>You can specify filters only when the mode is <code>verify</code>. You can specify up to 100 filters per listener.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: MutualAuthenticationAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "mode" in value:
        pairs.append((f"{key_prefix}Mode", str(value["mode"])))
    if "trust_store_arn" in value:
        pairs.append((f"{key_prefix}TrustStoreArn", str(value["trust_store_arn"])))
    if "ignore_client_certificate_expiry" in value:
        pairs.append(
            (
                f"{key_prefix}IgnoreClientCertificateExpiry",
                "true" if value["ignore_client_certificate_expiry"] else "false",
            )
        )
    if "trust_store_association_status" in value:
        import capo_elastic_load_balancing_v2.types.trust_store_association_status_enum

        capo_elastic_load_balancing_v2.types.trust_store_association_status_enum._serialize_query(
            value["trust_store_association_status"],
            pairs,
            f"{key_prefix}TrustStoreAssociationStatus",
        )
    if "advertise_trust_store_ca_names" in value:
        import capo_elastic_load_balancing_v2.types.advertise_trust_store_ca_names_enum

        capo_elastic_load_balancing_v2.types.advertise_trust_store_ca_names_enum._serialize_query(
            value["advertise_trust_store_ca_names"],
            pairs,
            f"{key_prefix}AdvertiseTrustStoreCaNames",
        )
    if "client_certificate_identity_filters" in value:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filters

        capo_elastic_load_balancing_v2.types.client_certificate_identity_filters._serialize_query(
            value["client_certificate_identity_filters"],
            pairs,
            f"{key_prefix}ClientCertificateIdentityFilters",
        )


def _deserialize_query(el: Element) -> MutualAuthenticationAttributes:
    out: MutualAuthenticationAttributes = {}  # type: ignore[typeddict-item]
    child_mode = el.find("Mode")
    if child_mode is not None:
        out["mode"] = str(child_mode.text or "")
    child_trust_store_arn = el.find("TrustStoreArn")
    if child_trust_store_arn is not None:
        out["trust_store_arn"] = str(child_trust_store_arn.text or "")
    child_ignore_client_certificate_expiry = el.find("IgnoreClientCertificateExpiry")
    if child_ignore_client_certificate_expiry is not None:
        out["ignore_client_certificate_expiry"] = (
            child_ignore_client_certificate_expiry.text or ""
        ).lower() == "true"
    child_trust_store_association_status = el.find("TrustStoreAssociationStatus")
    if child_trust_store_association_status is not None:
        import capo_elastic_load_balancing_v2.types.trust_store_association_status_enum

        out["trust_store_association_status"] = (
            capo_elastic_load_balancing_v2.types.trust_store_association_status_enum._deserialize_query(
                child_trust_store_association_status
            )
        )
    child_advertise_trust_store_ca_names = el.find("AdvertiseTrustStoreCaNames")
    if child_advertise_trust_store_ca_names is not None:
        import capo_elastic_load_balancing_v2.types.advertise_trust_store_ca_names_enum

        out["advertise_trust_store_ca_names"] = (
            capo_elastic_load_balancing_v2.types.advertise_trust_store_ca_names_enum._deserialize_query(
                child_advertise_trust_store_ca_names
            )
        )
    child_client_certificate_identity_filters = el.find(
        "ClientCertificateIdentityFilters"
    )
    if child_client_certificate_identity_filters is not None:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filters

        out["client_certificate_identity_filters"] = (
            capo_elastic_load_balancing_v2.types.client_certificate_identity_filters._deserialize_query(
                child_client_certificate_identity_filters
            )
        )
    return out
