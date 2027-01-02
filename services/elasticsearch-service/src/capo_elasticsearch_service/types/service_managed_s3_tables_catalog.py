"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ServiceManagedS3TablesCatalog``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.s3_tables_encryption_configuration


class ServiceManagedS3TablesCatalog(TypedDict, closed=True):
    encryption_configuration: NotRequired[
        "capo_elasticsearch_service.types.s3_tables_encryption_configuration.S3TablesEncryptionConfiguration"
    ]
    """<p>Encryption settings for the tables in the catalog.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceManagedS3TablesCatalog) -> dict:
    out: dict = {}
    if "encryption_configuration" in value:
        import capo_elasticsearch_service.types.s3_tables_encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_elasticsearch_service.types.s3_tables_encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ServiceManagedS3TablesCatalog:
    out: ServiceManagedS3TablesCatalog = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionConfiguration") is not None:
        import capo_elasticsearch_service.types.s3_tables_encryption_configuration

        out["encryption_configuration"] = (
            capo_elasticsearch_service.types.s3_tables_encryption_configuration._deserialize_json(
                data["EncryptionConfiguration"]
            )
        )
    return out
