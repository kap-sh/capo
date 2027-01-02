"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#CreateConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.certificate_authority_arn
    import capo_pca_connector_ad.types.client_token
    import capo_pca_connector_ad.types.directory_id
    import capo_pca_connector_ad.types.tags
    import capo_pca_connector_ad.types.vpc_information


class CreateConnectorRequest(TypedDict, closed=True):
    directory_id: "capo_pca_connector_ad.types.directory_id.DirectoryId"
    """<p>The identifier of the Active Directory.</p>"""
    certificate_authority_arn: (
        "capo_pca_connector_ad.types.certificate_authority_arn.CertificateAuthorityArn"
    )
    """<p> The Amazon Resource Name (ARN) of the certificate authority being used.</p>"""
    vpc_information: "capo_pca_connector_ad.types.vpc_information.VpcInformation"
    """<p>Information about your VPC and security groups used with the connector.</p>"""
    client_token: NotRequired["capo_pca_connector_ad.types.client_token.ClientToken"]
    """<p>Idempotency token.</p>"""
    tags: NotRequired["capo_pca_connector_ad.types.tags.Tags"]
    """<p>Metadata assigned to a connector consisting of a key-value pair.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateConnectorRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    import capo_pca_connector_ad.types.vpc_information

    out["VpcInformation"] = capo_pca_connector_ad.types.vpc_information._serialize_json(
        value["vpc_information"]
    )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_pca_connector_ad.types.tags

        out["Tags"] = capo_pca_connector_ad.types.tags._serialize_json(value["tags"])
    return out
