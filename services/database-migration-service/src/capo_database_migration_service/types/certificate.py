"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#Certificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.certificate_wallet
    import capo_database_migration_service.types.integer_optional
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class Certificate(TypedDict, closed=True):
    certificate_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>A customer-assigned name for the certificate. Identifiers must begin with a letter and must contain only ASCII letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens.</p>"""
    certificate_creation_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date that the certificate was created.</p>"""
    certificate_pem: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The contents of a <code>.pem</code> file, which contains an X.509 certificate.</p>"""
    certificate_wallet: NotRequired[
        "capo_database_migration_service.types.certificate_wallet.CertificateWallet"
    ]
    """<p>The location of an imported Oracle Wallet certificate for use with SSL. Example: <code>filebase64("${path.root}/rds-ca-2019-root.sso")</code> </p>"""
    certificate_arn: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the certificate.</p>"""
    certificate_owner: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The owner of the certificate.</p>"""
    valid_from_date: NotRequired["capo_database_migration_service.types.t_stamp.TStamp"]
    """<p>The beginning date that the certificate is valid.</p>"""
    valid_to_date: NotRequired["capo_database_migration_service.types.t_stamp.TStamp"]
    """<p>The final date that the certificate is valid.</p>"""
    signing_algorithm: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The signing algorithm for the certificate.</p>"""
    key_length: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The key length of the cryptographic algorithm being used.</p>"""
    kms_key_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>An KMS key identifier that is used to encrypt the certificate.</p> <p>If you don't specify a value for the <code>KmsKeyId</code> parameter, then DMS uses your default encryption key.</p> <p>KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Certificate:
    out: Certificate = {}  # type: ignore[typeddict-item]
    if data.get("CertificateIdentifier") is not None:
        out["certificate_identifier"] = data["CertificateIdentifier"]
    if data.get("CertificateCreationDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["certificate_creation_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["CertificateCreationDate"]
            )
        )
    if data.get("CertificatePem") is not None:
        out["certificate_pem"] = data["CertificatePem"]
    if data.get("CertificateWallet") is not None:
        import capo_database_migration_service.types.certificate_wallet

        out["certificate_wallet"] = (
            capo_database_migration_service.types.certificate_wallet._deserialize_aws_json_1_1(
                data["CertificateWallet"]
            )
        )
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    if data.get("CertificateOwner") is not None:
        out["certificate_owner"] = data["CertificateOwner"]
    if data.get("ValidFromDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["valid_from_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ValidFromDate"]
            )
        )
    if data.get("ValidToDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["valid_to_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ValidToDate"]
            )
        )
    if data.get("SigningAlgorithm") is not None:
        out["signing_algorithm"] = data["SigningAlgorithm"]
    if data.get("KeyLength") is not None:
        out["key_length"] = data["KeyLength"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    return out
