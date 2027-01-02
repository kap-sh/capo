"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationEventDatasetTargetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_dataset_arn
    import capo_supplychain.types.data_integration_event_dataset_operation_type


class DataIntegrationEventDatasetTargetConfiguration(TypedDict, closed=True):
    dataset_identifier: (
        "capo_supplychain.types.data_integration_dataset_arn.DataIntegrationDatasetArn"
    )
    """<p>The datalake dataset ARN identifier.</p>"""
    operation_type: "capo_supplychain.types.data_integration_event_dataset_operation_type.DataIntegrationEventDatasetOperationType"
    """<p>The target dataset load operation type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataIntegrationEventDatasetTargetConfiguration) -> dict:
    out: dict = {}
    out["datasetIdentifier"] = value["dataset_identifier"]
    import capo_supplychain.types.data_integration_event_dataset_operation_type

    out["operationType"] = (
        capo_supplychain.types.data_integration_event_dataset_operation_type._serialize_json(
            value["operation_type"]
        )
    )
    return out
