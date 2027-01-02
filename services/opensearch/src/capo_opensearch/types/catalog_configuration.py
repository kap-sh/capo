"""Generated from Smithy shape ``com.amazonaws.opensearch#CatalogConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError, SerializationError
from capo_opensearch.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_opensearch.types.service_managed_s3_tables_catalog


class CatalogConfigurationServiceManagedS3TablesMember(TypedDict, closed=True):
    ServiceManagedS3Tables: "capo_opensearch.types.service_managed_s3_tables_catalog.ServiceManagedS3TablesCatalog"


CatalogConfiguration: TypeAlias = (
    CatalogConfigurationServiceManagedS3TablesMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CatalogConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CatalogConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ServiceManagedS3Tables" in value:
        import capo_opensearch.types.service_managed_s3_tables_catalog

        return {
            "ServiceManagedS3Tables": capo_opensearch.types.service_managed_s3_tables_catalog._serialize_json(
                value["ServiceManagedS3Tables"]
            )
        }
    else:
        raise SerializationError("CatalogConfiguration: no variant present")


def _deserialize_json(data: dict) -> CatalogConfiguration:
    if data.get("ServiceManagedS3Tables") is not None:
        import capo_opensearch.types.service_managed_s3_tables_catalog

        return {
            "ServiceManagedS3Tables": capo_opensearch.types.service_managed_s3_tables_catalog._deserialize_json(
                data["ServiceManagedS3Tables"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CatalogConfiguration: no recognized variant key")
