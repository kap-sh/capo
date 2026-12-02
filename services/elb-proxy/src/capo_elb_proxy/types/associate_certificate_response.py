"""Generated from Smithy shape ``com.amazonaws.elbproxy#AssociateCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elb_proxy.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_association


class AssociateCertificateResponse(TypedDict, closed=True):
    certificate_association: (
        "capo_elb_proxy.types.certificate_association.CertificateAssociation"
    )
    """The certificate association."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociateCertificateResponse) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.certificate_association

    out["certificateAssociation"] = (
        capo_elb_proxy.types.certificate_association.serialize_cbor(
            value["certificate_association"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> AssociateCertificateResponse:
    out: AssociateCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateAssociation") is not None:
        import capo_elb_proxy.types.certificate_association

        out["certificate_association"] = (
            capo_elb_proxy.types.certificate_association.deserialize_cbor(
                data["certificateAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "AssociateCertificateResponse.certificate_association required"
        )
    return out
