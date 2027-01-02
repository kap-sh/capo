"""Generated from Smithy shape ``com.amazonaws.elbproxy#AssociateCertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_identifier
    import capo_elb_proxy.types.proxy_identifier


class AssociateCertificateRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    certificate_identifier: (
        "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier"
    )
    """The Amazon Resource Name (ARN) of the ACM certificate."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateCertificateRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    out["certificateIdentifier"] = value["certificate_identifier"]
    return out
