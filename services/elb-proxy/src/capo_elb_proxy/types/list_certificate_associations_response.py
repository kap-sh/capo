"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListCertificateAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_association_list
    import capo_elb_proxy.types.next_token


class ListCertificateAssociationsResponse(TypedDict, closed=True):
    items: (
        "capo_elb_proxy.types.certificate_association_list.CertificateAssociationList"
    )
    """Information about the certificate associations."""
    next_token: NotRequired["capo_elb_proxy.types.next_token.NextToken"]
    """If there are additional results, a pagination token for the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListCertificateAssociationsResponse) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.certificate_association_list

    out["items"] = capo_elb_proxy.types.certificate_association_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListCertificateAssociationsResponse:
    out: ListCertificateAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_elb_proxy.types.certificate_association_list

        out["items"] = (
            capo_elb_proxy.types.certificate_association_list.deserialize_cbor(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
