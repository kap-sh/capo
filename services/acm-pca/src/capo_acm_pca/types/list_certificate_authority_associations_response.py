"""Generated from Smithy shape ``com.amazonaws.acmpca#ListCertificateAuthorityAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.association_list
    import capo_acm_pca.types.next_token
    import capo_acm_pca.types.service_affiliation


class ListCertificateAuthorityAssociationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_acm_pca.types.next_token.NextToken"]
    """<p>When the list is truncated, this value is present and should be used for the <code>NextToken</code> parameter in a subsequent pagination request.</p>"""
    associations: NotRequired["capo_acm_pca.types.association_list.AssociationList"]
    """<p>Summary information about each Amazon Web Services resource associated with the private CA.</p>"""
    service_affiliation: NotRequired[
        "capo_acm_pca.types.service_affiliation.ServiceAffiliation"
    ]
    """<p>Service-affiliation details for the CA whose associations are listed. Present only when the CA is service-affiliated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListCertificateAuthorityAssociationsResponse:
    out: ListCertificateAuthorityAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Associations") is not None:
        import capo_acm_pca.types.association_list

        out["associations"] = (
            capo_acm_pca.types.association_list._deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    if data.get("ServiceAffiliation") is not None:
        import capo_acm_pca.types.service_affiliation

        out["service_affiliation"] = (
            capo_acm_pca.types.service_affiliation._deserialize_aws_json_1_1(
                data["ServiceAffiliation"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCertificateAuthorityAssociationsResponse:
    out: ListCertificateAuthorityAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Associations") is not None:
        import capo_acm_pca.types.association_list

        out["associations"] = capo_acm_pca.types.association_list._deserialize_cbor(
            data["Associations"]
        )
    if data.get("ServiceAffiliation") is not None:
        import capo_acm_pca.types.service_affiliation

        out["service_affiliation"] = (
            capo_acm_pca.types.service_affiliation._deserialize_cbor(
                data["ServiceAffiliation"]
            )
        )
    return out
