"""Generated from Smithy shape ``com.amazonaws.s3tables#DeleteStorageLensConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_configuration_id


class DeleteStorageLensConfigurationRequest(TypedDict, closed=True):
    storage_lens_id: (
        "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId"
    )
    """<p>The ID of the S3 Storage Lens configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteStorageLensConfigurationRequest) -> dict:
    out: dict = {}
    return out
