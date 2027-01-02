"""Generated from Smithy shape ``com.amazonaws.iot#CACertificateDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.auto_registration_status
    import capo_iot.types.aws_account_id
    import capo_iot.types.ca_certificate_status
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_id
    import capo_iot.types.certificate_mode
    import capo_iot.types.certificate_pem
    import capo_iot.types.certificate_validity
    import capo_iot.types.customer_version
    import capo_iot.types.date_type
    import capo_iot.types.generation_id


class CACertificateDescription(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>The CA certificate ARN.</p>"""
    certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The CA certificate ID.</p>"""
    status: NotRequired["capo_iot.types.ca_certificate_status.CACertificateStatus"]
    """<p>The status of a CA certificate.</p>"""
    certificate_pem: NotRequired["capo_iot.types.certificate_pem.CertificatePem"]
    """<p>The CA certificate data, in PEM format.</p>"""
    owned_by: NotRequired["capo_iot.types.aws_account_id.AwsAccountId"]
    """<p>The owner of the CA certificate.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the CA certificate was created.</p>"""
    auto_registration_status: NotRequired[
        "capo_iot.types.auto_registration_status.AutoRegistrationStatus"
    ]
    """<p>Whether the CA certificate configured for auto registration of device certificates. Valid values are "ENABLE" and "DISABLE"</p>"""
    last_modified_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the CA certificate was last modified.</p>"""
    customer_version: NotRequired["capo_iot.types.customer_version.CustomerVersion"]
    """<p>The customer version of the CA certificate.</p>"""
    generation_id: NotRequired["capo_iot.types.generation_id.GenerationId"]
    """<p>The generation ID of the CA certificate.</p>"""
    validity: NotRequired["capo_iot.types.certificate_validity.CertificateValidity"]
    """<p>When the CA certificate is valid.</p>"""
    certificate_mode: NotRequired["capo_iot.types.certificate_mode.CertificateMode"]
    """<p>The mode of the CA. </p> <p>All the device certificates that are registered using this CA will be registered in the same mode as the CA. For more information about certificate mode for device certificates, see <a href="https://docs.aws.amazon.com/iot/latest/apireference/API_CertificateDescription.html#iot-Type-CertificateDescription-certificateMode">certificate mode</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CACertificateDescription:
    out: CACertificateDescription = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    if data.get("status") is not None:
        import capo_iot.types.ca_certificate_status

        out["status"] = capo_iot.types.ca_certificate_status._deserialize_json(
            data["status"]
        )
    if data.get("certificatePem") is not None:
        out["certificate_pem"] = data["certificatePem"]
    if data.get("ownedBy") is not None:
        out["owned_by"] = data["ownedBy"]
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    if data.get("autoRegistrationStatus") is not None:
        import capo_iot.types.auto_registration_status

        out["auto_registration_status"] = (
            capo_iot.types.auto_registration_status._deserialize_json(
                data["autoRegistrationStatus"]
            )
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.date_type

        out["last_modified_date"] = capo_iot.types.date_type._deserialize_json(
            data["lastModifiedDate"]
        )
    if data.get("customerVersion") is not None:
        out["customer_version"] = data["customerVersion"]
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    if data.get("validity") is not None:
        import capo_iot.types.certificate_validity

        out["validity"] = capo_iot.types.certificate_validity._deserialize_json(
            data["validity"]
        )
    if data.get("certificateMode") is not None:
        import capo_iot.types.certificate_mode

        out["certificate_mode"] = capo_iot.types.certificate_mode._deserialize_json(
            data["certificateMode"]
        )
    return out
