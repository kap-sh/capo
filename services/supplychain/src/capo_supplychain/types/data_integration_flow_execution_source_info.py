"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationFlowExecutionSourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_dataset_source
    import capo_supplychain.types.data_integration_flow_s3_source
    import capo_supplychain.types.data_integration_flow_source_type


class DataIntegrationFlowExecutionSourceInfo(TypedDict, closed=True):
    source_type: "capo_supplychain.types.data_integration_flow_source_type.DataIntegrationFlowSourceType"
    """<p>The data integration flow execution source type.</p>"""
    s3_source: NotRequired[
        "capo_supplychain.types.data_integration_flow_s3_source.DataIntegrationFlowS3Source"
    ]
    """<p>The source details of a flow execution with S3 source.</p>"""
    dataset_source: NotRequired[
        "capo_supplychain.types.data_integration_flow_dataset_source.DataIntegrationFlowDatasetSource"
    ]
    """<p>The source details of a flow execution with dataset source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataIntegrationFlowExecutionSourceInfo:
    out: DataIntegrationFlowExecutionSourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("sourceType") is not None:
        import capo_supplychain.types.data_integration_flow_source_type

        out["source_type"] = (
            capo_supplychain.types.data_integration_flow_source_type._deserialize_json(
                data["sourceType"]
            )
        )
    else:
        import typing

        out["source_type"] = typing.cast(
            "capo_supplychain.types.data_integration_flow_source_type.DataIntegrationFlowSourceType",
            "",
        )
    if data.get("s3Source") is not None:
        import capo_supplychain.types.data_integration_flow_s3_source

        out["s3_source"] = (
            capo_supplychain.types.data_integration_flow_s3_source._deserialize_json(
                data["s3Source"]
            )
        )
    if data.get("datasetSource") is not None:
        import capo_supplychain.types.data_integration_flow_dataset_source

        out["dataset_source"] = (
            capo_supplychain.types.data_integration_flow_dataset_source._deserialize_json(
                data["datasetSource"]
            )
        )
    return out
