"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#CreateStorageConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.storage_configuration


class CreateStorageConfigurationResponse(TypedDict, closed=True):
    storage_configuration: NotRequired[
        "capo_ivs_realtime.types.storage_configuration.StorageConfiguration"
    ]
    """<p>The StorageConfiguration that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateStorageConfigurationResponse:
    out: CreateStorageConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("storageConfiguration") is not None:
        import capo_ivs_realtime.types.storage_configuration

        out["storage_configuration"] = (
            capo_ivs_realtime.types.storage_configuration._deserialize_json(
                data["storageConfiguration"]
            )
        )
    return out
