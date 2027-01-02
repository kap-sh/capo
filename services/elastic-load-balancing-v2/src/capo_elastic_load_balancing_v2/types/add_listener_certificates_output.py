"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AddListenerCertificatesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.certificate_list


class AddListenerCertificatesOutput(TypedDict, closed=True):
    certificates: NotRequired[
        "capo_elastic_load_balancing_v2.types.certificate_list.CertificateList"
    ]
    """<p>Information about the certificates in the certificate list.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AddListenerCertificatesOutput:
    out: AddListenerCertificatesOutput = {}  # type: ignore[typeddict-item]
    child_certificates = el.find("Certificates")
    if child_certificates is not None:
        import capo_elastic_load_balancing_v2.types.certificate_list

        out["certificates"] = (
            capo_elastic_load_balancing_v2.types.certificate_list._deserialize_query(
                child_certificates
            )
        )
    return out
