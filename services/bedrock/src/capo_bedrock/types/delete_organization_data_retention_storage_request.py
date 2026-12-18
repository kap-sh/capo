"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteOrganizationDataRetentionStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_model_provider


class DeleteOrganizationDataRetentionStorageRequest(TypedDict, closed=True):
    model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider"
    """<p>The model provider whose retention storage configuration is addressed by this request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteOrganizationDataRetentionStorageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteOrganizationDataRetentionStorageRequest:
    out: DeleteOrganizationDataRetentionStorageRequest = {}  # type: ignore[typeddict-item]
    if data.get("modelProvider") is not None:
        import capo_bedrock.types.data_retention_storage_model_provider

        out["model_provider"] = (
            capo_bedrock.types.data_retention_storage_model_provider.deserialize_json(
                data["modelProvider"]
            )
        )
    else:
        import typing

        out["model_provider"] = typing.cast(
            "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
            "",
        )
    return out
