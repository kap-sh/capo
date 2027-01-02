"""Generated from Smithy shape ``com.amazonaws.connect#ListInstanceStorageConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_storage_configs
    import capo_connect.types.next_token


class ListInstanceStorageConfigsResponse(TypedDict, closed=True):
    storage_configs: NotRequired[
        "capo_connect.types.instance_storage_configs.InstanceStorageConfigs"
    ]
    """<p>A valid storage type.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInstanceStorageConfigsResponse:
    out: ListInstanceStorageConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("StorageConfigs") is not None:
        import capo_connect.types.instance_storage_configs

        out["storage_configs"] = (
            capo_connect.types.instance_storage_configs._deserialize_json(
                data["StorageConfigs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
