"""Generated from Smithy shape ``com.amazonaws.s3tables#GetStorageLensConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_configuration_id


class GetStorageLensConfigurationRequest(TypedDict, closed=True):
    storage_lens_id: (
        "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId"
    )
    """<p>The ID of the S3 Storage Lens configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetStorageLensConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetStorageLensConfigurationRequest:
    out: GetStorageLensConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("storageLensId") is not None:
        out["storage_lens_id"] = data["storageLensId"]
    else:
        out["storage_lens_id"] = ""
    return out
