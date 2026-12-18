"""Generated from Smithy shape ``com.amazonaws.bedrock#PutProjectDataRetentionStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_configuration
    import capo_bedrock.types.data_retention_storage_destination
    import capo_bedrock.types.data_retention_storage_model_provider
    import capo_bedrock.types.project_identifier


class PutProjectDataRetentionStorageRequest(TypedDict, closed=True):
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead.</p>"""
    model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider"
    """<p>The model provider whose retention storage configuration is addressed by this request.</p>"""
    storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination"
    """<p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>"""
    storage_configuration: NotRequired[
        "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
    ]
    """<p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutProjectDataRetentionStorageRequest) -> dict:
    out: dict = {}
    import capo_bedrock.types.data_retention_storage_destination

    out["storageDestination"] = (
        capo_bedrock.types.data_retention_storage_destination.serialize_json(
            value["storage_destination"]
        )
    )
    if "storage_configuration" in value:
        import capo_bedrock.types.data_retention_storage_configuration

        out["storageConfiguration"] = (
            capo_bedrock.types.data_retention_storage_configuration.serialize_json(
                value["storage_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> PutProjectDataRetentionStorageRequest:
    out: PutProjectDataRetentionStorageRequest = {}  # type: ignore[typeddict-item]
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    else:
        out["project_identifier"] = ""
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
    if data.get("storageDestination") is not None:
        import capo_bedrock.types.data_retention_storage_destination

        out["storage_destination"] = (
            capo_bedrock.types.data_retention_storage_destination.deserialize_json(
                data["storageDestination"]
            )
        )
    else:
        import typing

        out["storage_destination"] = typing.cast(
            "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
            "",
        )
    if data.get("storageConfiguration") is not None:
        import capo_bedrock.types.data_retention_storage_configuration

        out["storage_configuration"] = (
            capo_bedrock.types.data_retention_storage_configuration.deserialize_json(
                data["storageConfiguration"]
            )
        )
    return out
