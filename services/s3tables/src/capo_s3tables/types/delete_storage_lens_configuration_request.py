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
def serialize_json(value: DeleteStorageLensConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteStorageLensConfigurationRequest:
    out: DeleteStorageLensConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("storageLensId") is not None:
        out["storage_lens_id"] = data["storageLensId"]
    else:
        out["storage_lens_id"] = ""
    return out
