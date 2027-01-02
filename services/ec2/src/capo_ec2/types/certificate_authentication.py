"""Generated from Smithy shape ``com.amazonaws.ec2#CertificateAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CertificateAuthentication(TypedDict, closed=True):
    client_root_certificate_chain: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the client certificate. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CertificateAuthentication:
    out: CertificateAuthentication = {}  # type: ignore[typeddict-item]
    child_client_root_certificate_chain = el.find("clientRootCertificateChain")
    if child_client_root_certificate_chain is not None:
        out["client_root_certificate_chain"] = str(
            child_client_root_certificate_chain.text or ""
        )
    return out
