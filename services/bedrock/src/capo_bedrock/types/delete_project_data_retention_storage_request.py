"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteProjectDataRetentionStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_model_provider
    import capo_bedrock.types.project_identifier


class DeleteProjectDataRetentionStorageRequest(TypedDict, closed=True):
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>"""
    model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider"
    """<p>The model provider whose retention storage configuration is addressed by this request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProjectDataRetentionStorageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProjectDataRetentionStorageRequest:
    out: DeleteProjectDataRetentionStorageRequest = {}  # type: ignore[typeddict-item]
    return out
