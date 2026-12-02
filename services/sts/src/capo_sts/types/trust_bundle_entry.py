"""Generated from Smithy shape ``com.amazonaws.sts#TrustBundleEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.trust_bundle_document_type
    import capo_sts.types.trust_domain_type


class TrustBundleEntry(TypedDict, closed=True):
    trust_domain: "capo_sts.types.trust_domain_type.trustDomainType"
    """<p>The SPIFFE trust domain that the trust bundle is for, for example <code>example.org</code>. The SPIFFE IDs of workloads in this trust domain begin with <code>spiffe://</code> followed by the trust domain.</p>"""
    bundle: "capo_sts.types.trust_bundle_document_type.trustBundleDocumentType"
    """<p>The SPIFFE trust bundle for the trust domain, as a JSON document. The document is a JSON Web Key (JWK) Set, as defined in <a href="https://tools.ietf.org/html/rfc7517">RFC 7517</a>, with the following members:</p> <ul> <li> <p> <code>spiffe_refresh_hint</code> – How often, in seconds, to get the trust bundle again.</p> </li> <li> <p> <code>keys</code> – The public keys for the trust domain. A key with a <code>use</code> value of <code>x509-svid</code> verifies X509-SVIDs, and its <code>x5c</code> member contains the root certificate authority (CA) certificate. A key with a <code>use</code> value of <code>jwt-svid</code> verifies JWT-SVIDs, and its <code>kid</code> member matches the <code>kid</code> header of the JWT-SVIDs that it signs.</p> </li> </ul> <p>For more information, see <a href="https://github.com/spiffe/spiffe/blob/main/standards/SPIFFE_Trust_Domain_and_Bundle.md">SPIFFE Trust Domain and Bundle</a>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: TrustBundleEntry, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TrustDomain", str(value["trust_domain"])))
    pairs.append((f"{key_prefix}Bundle", str(value["bundle"])))


def deserialize_query(el: Element) -> TrustBundleEntry:
    out: TrustBundleEntry = {}  # type: ignore[typeddict-item]
    child_trust_domain = el.find("TrustDomain")
    if child_trust_domain is not None:
        out["trust_domain"] = str(child_trust_domain.text or "")
    else:
        out["trust_domain"] = ""
    child_bundle = el.find("Bundle")
    if child_bundle is not None:
        out["bundle"] = str(child_bundle.text or "")
    else:
        out["bundle"] = ""
    return out
