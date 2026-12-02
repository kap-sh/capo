"""Generated from Smithy shape ``com.amazonaws.bedrock#GetAccountDataRetentionStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_model_provider


class GetAccountDataRetentionStorageRequest(TypedDict, closed=True):
    model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider"
    """<p>The model provider whose retention storage configuration is addressed by this request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAccountDataRetentionStorageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAccountDataRetentionStorageRequest:
    out: GetAccountDataRetentionStorageRequest = {}  # type: ignore[typeddict-item]
    return out
