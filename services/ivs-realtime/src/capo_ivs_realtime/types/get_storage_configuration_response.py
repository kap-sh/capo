"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#GetStorageConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.storage_configuration


class GetStorageConfigurationResponse(TypedDict, closed=True):
    storage_configuration: NotRequired[
        "capo_ivs_realtime.types.storage_configuration.StorageConfiguration"
    ]
    """<p>The StorageConfiguration that was returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStorageConfigurationResponse:
    out: GetStorageConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("storageConfiguration") is not None:
        import capo_ivs_realtime.types.storage_configuration

        out["storage_configuration"] = (
            capo_ivs_realtime.types.storage_configuration._deserialize_json(
                data["storageConfiguration"]
            )
        )
    return out
