"""Generated from Smithy shape ``com.amazonaws.s3tables#GetTableStorageClassResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3tables.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3tables.types.storage_class_configuration


class GetTableStorageClassResponse(TypedDict, closed=True):
    storage_class_configuration: (
        "capo_s3tables.types.storage_class_configuration.StorageClassConfiguration"
    )
    """<p>The storage class configuration for the table.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTableStorageClassResponse:
    out: GetTableStorageClassResponse = {}  # type: ignore[typeddict-item]
    if data.get("storageClassConfiguration") is not None:
        import capo_s3tables.types.storage_class_configuration

        out["storage_class_configuration"] = (
            capo_s3tables.types.storage_class_configuration._deserialize_json(
                data["storageClassConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetTableStorageClassResponse.storage_class_configuration required"
        )
    return out
