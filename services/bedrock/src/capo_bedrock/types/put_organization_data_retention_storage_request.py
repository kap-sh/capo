"""Generated from Smithy shape ``com.amazonaws.bedrock#PutOrganizationDataRetentionStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_configuration
    import capo_bedrock.types.data_retention_storage_destination
    import capo_bedrock.types.data_retention_storage_model_provider


class PutOrganizationDataRetentionStorageRequest(TypedDict, closed=True):
    model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider"
    """<p>The model provider whose retention storage configuration is addressed by this request.</p>"""
    storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination"
    """<p>Where retained data is delivered for this scope. customer_managed requires storageConfiguration; amazon_managed forbids it.</p>"""
    storage_configuration: NotRequired[
        "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
    ]
    """<p>Destination bucket and key. Required when storageDestination is customer_managed; rejected with ValidationException when amazon_managed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutOrganizationDataRetentionStorageRequest) -> dict:
    out: dict = {}
    import capo_bedrock.types.data_retention_storage_destination

    out["storageDestination"] = (
        capo_bedrock.types.data_retention_storage_destination._serialize_json(
            value["storage_destination"]
        )
    )
    if "storage_configuration" in value:
        import capo_bedrock.types.data_retention_storage_configuration

        out["storageConfiguration"] = (
            capo_bedrock.types.data_retention_storage_configuration._serialize_json(
                value["storage_configuration"]
            )
        )
    return out
