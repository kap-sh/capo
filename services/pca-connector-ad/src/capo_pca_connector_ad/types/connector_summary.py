"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ConnectorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_pca_connector_ad.types.certificate_authority_arn
    import capo_pca_connector_ad.types.connector_arn
    import capo_pca_connector_ad.types.connector_status
    import capo_pca_connector_ad.types.connector_status_reason
    import capo_pca_connector_ad.types.directory_id
    import capo_pca_connector_ad.types.vpc_information


class ConnectorSummary(TypedDict, closed=True):
    arn: NotRequired["capo_pca_connector_ad.types.connector_arn.ConnectorArn"]
    """<p> The Amazon Resource Name (ARN) that was returned when you called <a href="https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html">CreateConnector</a>.</p>"""
    certificate_authority_arn: NotRequired[
        "capo_pca_connector_ad.types.certificate_authority_arn.CertificateAuthorityArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the certificate authority being used.</p>"""
    certificate_enrollment_policy_server_endpoint: NotRequired["str"]
    """<p>Certificate enrollment endpoint for Active Directory domain-joined objects to request certificates.</p>"""
    directory_id: NotRequired["capo_pca_connector_ad.types.directory_id.DirectoryId"]
    """<p>The identifier of the Active Directory.</p>"""
    vpc_information: NotRequired[
        "capo_pca_connector_ad.types.vpc_information.VpcInformation"
    ]
    """<p>Information of the VPC and security group(s) used with the connector.</p>"""
    status: NotRequired["capo_pca_connector_ad.types.connector_status.ConnectorStatus"]
    """<p>Status of the connector. Status can be creating, active, deleting, or failed.</p>"""
    status_reason: NotRequired[
        "capo_pca_connector_ad.types.connector_status_reason.ConnectorStatusReason"
    ]
    """<p>Additional information about the connector status if the status is failed.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the connector was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the connector was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorSummary:
    out: ConnectorSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("CertificateEnrollmentPolicyServerEndpoint") is not None:
        out["certificate_enrollment_policy_server_endpoint"] = data[
            "CertificateEnrollmentPolicyServerEndpoint"
        ]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("VpcInformation") is not None:
        import capo_pca_connector_ad.types.vpc_information

        out["vpc_information"] = (
            capo_pca_connector_ad.types.vpc_information._deserialize_json(
                data["VpcInformation"]
            )
        )
    if data.get("Status") is not None:
        import capo_pca_connector_ad.types.connector_status

        out["status"] = capo_pca_connector_ad.types.connector_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusReason") is not None:
        import capo_pca_connector_ad.types.connector_status_reason

        out["status_reason"] = (
            capo_pca_connector_ad.types.connector_status_reason._deserialize_json(
                data["StatusReason"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_pca_connector_ad.types._prelude.timestamp

        out["created_at"] = (
            capo_pca_connector_ad.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_pca_connector_ad.types._prelude.timestamp

        out["updated_at"] = (
            capo_pca_connector_ad.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out
