"""Generated from Smithy shape ``com.amazonaws.s3tables#GetStorageLensConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3tables.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_configuration


class GetStorageLensConfigurationResponse(TypedDict, closed=True):
    storage_lens_configuration: (
        "capo_s3tables.types.storage_lens_configuration.StorageLensConfiguration"
    )
    """<p>The S3 Storage Lens configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStorageLensConfigurationResponse:
    out: GetStorageLensConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("storageLensConfiguration") is not None:
        import capo_s3tables.types.storage_lens_configuration

        out["storage_lens_configuration"] = (
            capo_s3tables.types.storage_lens_configuration._deserialize_json(
                data["storageLensConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetStorageLensConfigurationResponse.storage_lens_configuration required"
        )
    return out
