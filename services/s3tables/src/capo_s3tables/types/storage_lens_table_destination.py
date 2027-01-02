"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensTableDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.encryption_configuration


class StorageLensTableDestination(TypedDict, closed=True):
    is_enabled: "bool"
    """<p>Specifies whether the export to tables is enabled. When set to <code>true</code>, S3 Storage Lens exports metrics to tables in addition to any other destinations that you configure.</p>"""
    encryption: NotRequired[
        "capo_s3tables.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The server-side encryption for the tables that S3 Storage Lens exports metrics to. To use SSE-KMS, set <code>sseAlgorithm</code> to <code>aws:kms</code> and specify <code>kmsKeyArn</code>. The KMS key must be in the same Region as the configuration. After S3 Storage Lens creates the tables, you can't change their encryption.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensTableDestination) -> dict:
    out: dict = {}
    out["isEnabled"] = value["is_enabled"]
    if "encryption" in value:
        import capo_s3tables.types.encryption_configuration

        out["encryption"] = (
            capo_s3tables.types.encryption_configuration._serialize_json(
                value["encryption"]
            )
        )
    return out


def _deserialize_json(data: dict) -> StorageLensTableDestination:
    out: StorageLensTableDestination = {}  # type: ignore[typeddict-item]
    if data.get("isEnabled") is not None:
        out["is_enabled"] = data["isEnabled"]
    else:
        out["is_enabled"] = False
    if data.get("encryption") is not None:
        import capo_s3tables.types.encryption_configuration

        out["encryption"] = (
            capo_s3tables.types.encryption_configuration._deserialize_json(
                data["encryption"]
            )
        )
    return out
