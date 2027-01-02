"""Generated from Smithy shape ``com.amazonaws.connect#DescribeInstanceStorageConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_storage_config


class DescribeInstanceStorageConfigResponse(TypedDict, closed=True):
    storage_config: NotRequired[
        "capo_connect.types.instance_storage_config.InstanceStorageConfig"
    ]
    """<p>A valid storage type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInstanceStorageConfigResponse:
    out: DescribeInstanceStorageConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageConfig") is not None:
        import capo_connect.types.instance_storage_config

        out["storage_config"] = (
            capo_connect.types.instance_storage_config._deserialize_json(
                data["StorageConfig"]
            )
        )
    return out
