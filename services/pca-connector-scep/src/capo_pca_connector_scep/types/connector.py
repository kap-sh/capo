"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#Connector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_pca_connector_scep.types.certificate_authority_arn
    import capo_pca_connector_scep.types.connector_arn
    import capo_pca_connector_scep.types.connector_status
    import capo_pca_connector_scep.types.connector_status_reason
    import capo_pca_connector_scep.types.connector_type
    import capo_pca_connector_scep.types.mobile_device_management
    import capo_pca_connector_scep.types.open_id_configuration


class Connector(TypedDict, closed=True):
    arn: NotRequired["capo_pca_connector_scep.types.connector_arn.ConnectorArn"]
    """<p>The Amazon Resource Name (ARN) of the connector.</p>"""
    certificate_authority_arn: NotRequired[
        "capo_pca_connector_scep.types.certificate_authority_arn.CertificateAuthorityArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the certificate authority associated with the connector.</p>"""
    type: NotRequired["capo_pca_connector_scep.types.connector_type.ConnectorType"]
    """<p>The connector type.</p>"""
    mobile_device_management: NotRequired[
        "capo_pca_connector_scep.types.mobile_device_management.MobileDeviceManagement"
    ]
    """<p>Contains settings relevant to the mobile device management system that you chose for the connector. If you didn't configure <code>MobileDeviceManagement</code>, then the connector is for general-purpose use and this object is empty.</p>"""
    open_id_configuration: NotRequired[
        "capo_pca_connector_scep.types.open_id_configuration.OpenIdConfiguration"
    ]
    """<p>Contains OpenID Connect (OIDC) parameters for use with Connector for SCEP for Microsoft Intune. For more information about using Connector for SCEP for Microsoft Intune, see <a href="https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html">Using Connector for SCEP for Microsoft Intune</a>.</p>"""
    status: NotRequired[
        "capo_pca_connector_scep.types.connector_status.ConnectorStatus"
    ]
    """<p>The connector's status.</p>"""
    status_reason: NotRequired[
        "capo_pca_connector_scep.types.connector_status_reason.ConnectorStatusReason"
    ]
    """<p>Information about why connector creation failed, if status is <code>FAILED</code>.</p>"""
    endpoint: NotRequired["str"]
    """<p>The connector's HTTPS public SCEP URL.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the connector was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the connector was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Connector:
    out: Connector = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("Type") is not None:
        import capo_pca_connector_scep.types.connector_type

        out["type"] = capo_pca_connector_scep.types.connector_type._deserialize_json(
            data["Type"]
        )
    if data.get("MobileDeviceManagement") is not None:
        import capo_pca_connector_scep.types.mobile_device_management

        out["mobile_device_management"] = (
            capo_pca_connector_scep.types.mobile_device_management._deserialize_json(
                data["MobileDeviceManagement"]
            )
        )
    if data.get("OpenIdConfiguration") is not None:
        import capo_pca_connector_scep.types.open_id_configuration

        out["open_id_configuration"] = (
            capo_pca_connector_scep.types.open_id_configuration._deserialize_json(
                data["OpenIdConfiguration"]
            )
        )
    if data.get("Status") is not None:
        import capo_pca_connector_scep.types.connector_status

        out["status"] = (
            capo_pca_connector_scep.types.connector_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        import capo_pca_connector_scep.types.connector_status_reason

        out["status_reason"] = (
            capo_pca_connector_scep.types.connector_status_reason._deserialize_json(
                data["StatusReason"]
            )
        )
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    if data.get("CreatedAt") is not None:
        import capo_pca_connector_scep.types._prelude.timestamp

        out["created_at"] = (
            capo_pca_connector_scep.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_pca_connector_scep.types._prelude.timestamp

        out["updated_at"] = (
            capo_pca_connector_scep.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out
