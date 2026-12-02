"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaMetadataCertificateAuthority``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.private_ca_certificate_authority_type
    import capo_acm.types.private_ca_certificate_authority_usage_mode
    import capo_acm.types.private_ca_key_storage_security_standard
    import capo_acm.types.private_ca_metadata_certificate_authority_status


class PrivateCaMetadataCertificateAuthority(TypedDict, closed=True):
    updated_at: "datetime.datetime"
    """When the inventory last read this from AWS Private CA, in UTC. This is the inventory's time, not a time AWS Private CA reports."""
    status: NotRequired[
        "capo_acm.types.private_ca_metadata_certificate_authority_status.PrivateCaMetadataCertificateAuthorityStatus"
    ]
    """AWS Private CA Status: where the certificate authority is in its lifecycle. Some values might never appear here, because the inventory records only the certificate authorities it tracks."""
    type: NotRequired[
        "capo_acm.types.private_ca_certificate_authority_type.PrivateCaCertificateAuthorityType"
    ]
    """AWS Private CA Type: root or subordinate."""
    usage_mode: NotRequired[
        "capo_acm.types.private_ca_certificate_authority_usage_mode.PrivateCaCertificateAuthorityUsageMode"
    ]
    """AWS Private CA UsageMode: what certificates the certificate authority issues."""
    key_storage_security_standard: NotRequired[
        "capo_acm.types.private_ca_key_storage_security_standard.PrivateCaKeyStorageSecurityStandard"
    ]
    """AWS Private CA KeyStorageSecurityStandard: how the certificate authority's private key is stored."""
    serial: NotRequired["str"]
    """AWS Private CA Serial: the serial number of the certificate authority's certificate, as AWS Private CA reports it."""
    not_before: NotRequired["datetime.datetime"]
    """AWS Private CA NotBefore: the start of the validity period of the certificate authority's certificate."""
    not_after: NotRequired["datetime.datetime"]
    """AWS Private CA NotAfter: the end of the validity period of the certificate authority's certificate."""
    created_at: NotRequired["datetime.datetime"]
    """AWS Private CA CreatedAt: when the certificate authority was created."""
    last_state_change_at: NotRequired["datetime.datetime"]
    """AWS Private CA LastStateChangeAt: when the certificate authority's Status last changed."""
    restorable_until: NotRequired["datetime.datetime"]
    """AWS Private CA RestorableUntil: until when a deleted certificate authority can be restored. Present only when Status is DELETED."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaMetadataCertificateAuthority) -> dict:
    out: dict = {}
    import capo_acm.types._prelude.timestamp

    out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["updated_at"]
    )
    if "status" in value:
        import capo_acm.types.private_ca_metadata_certificate_authority_status

        out["Status"] = (
            capo_acm.types.private_ca_metadata_certificate_authority_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "type" in value:
        import capo_acm.types.private_ca_certificate_authority_type

        out["Type"] = (
            capo_acm.types.private_ca_certificate_authority_type.serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "usage_mode" in value:
        import capo_acm.types.private_ca_certificate_authority_usage_mode

        out["UsageMode"] = (
            capo_acm.types.private_ca_certificate_authority_usage_mode.serialize_aws_json_1_1(
                value["usage_mode"]
            )
        )
    if "key_storage_security_standard" in value:
        import capo_acm.types.private_ca_key_storage_security_standard

        out["KeyStorageSecurityStandard"] = (
            capo_acm.types.private_ca_key_storage_security_standard.serialize_aws_json_1_1(
                value["key_storage_security_standard"]
            )
        )
    if "serial" in value:
        out["Serial"] = value["serial"]
    if "not_before" in value:
        import capo_acm.types._prelude.timestamp

        out["NotBefore"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["not_before"]
        )
    if "not_after" in value:
        import capo_acm.types._prelude.timestamp

        out["NotAfter"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["not_after"]
        )
    if "created_at" in value:
        import capo_acm.types._prelude.timestamp

        out["CreatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "last_state_change_at" in value:
        import capo_acm.types._prelude.timestamp

        out["LastStateChangeAt"] = (
            capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
                value["last_state_change_at"]
            )
        )
    if "restorable_until" in value:
        import capo_acm.types._prelude.timestamp

        out["RestorableUntil"] = (
            capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
                value["restorable_until"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PrivateCaMetadataCertificateAuthority:
    out: PrivateCaMetadataCertificateAuthority = {}  # type: ignore[typeddict-item]
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Status") is not None:
        import capo_acm.types.private_ca_metadata_certificate_authority_status

        out["status"] = (
            capo_acm.types.private_ca_metadata_certificate_authority_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Type") is not None:
        import capo_acm.types.private_ca_certificate_authority_type

        out["type"] = (
            capo_acm.types.private_ca_certificate_authority_type.deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("UsageMode") is not None:
        import capo_acm.types.private_ca_certificate_authority_usage_mode

        out["usage_mode"] = (
            capo_acm.types.private_ca_certificate_authority_usage_mode.deserialize_aws_json_1_1(
                data["UsageMode"]
            )
        )
    if data.get("KeyStorageSecurityStandard") is not None:
        import capo_acm.types.private_ca_key_storage_security_standard

        out["key_storage_security_standard"] = (
            capo_acm.types.private_ca_key_storage_security_standard.deserialize_aws_json_1_1(
                data["KeyStorageSecurityStandard"]
            )
        )
    if data.get("Serial") is not None:
        out["serial"] = data["Serial"]
    if data.get("NotBefore") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_before"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotBefore"]
        )
    if data.get("NotAfter") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_after"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotAfter"]
        )
    if data.get("CreatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["created_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("LastStateChangeAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["last_state_change_at"] = (
            capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
                data["LastStateChangeAt"]
            )
        )
    if data.get("RestorableUntil") is not None:
        import capo_acm.types._prelude.timestamp

        out["restorable_until"] = (
            capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
                data["RestorableUntil"]
            )
        )
    return out
