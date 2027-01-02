"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeModelStat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_version
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.long


class EdgeModelStat(TypedDict, closed=True):
    model_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model.</p>"""
    model_version: NotRequired["capo_sagemaker.types.edge_version.EdgeVersion"]
    """<p>The model version.</p>"""
    offline_device_count: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The number of devices that have this model version and do not have a heart beat.</p>"""
    connected_device_count: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The number of devices that have this model version and have a heart beat. </p>"""
    active_device_count: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The number of devices that have this model version, a heart beat, and are currently running.</p>"""
    sampling_device_count: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The number of devices with this model version and are producing sample data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EdgeModelStat:
    out: EdgeModelStat = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelVersion") is not None:
        out["model_version"] = data["ModelVersion"]
    if data.get("OfflineDeviceCount") is not None:
        out["offline_device_count"] = data["OfflineDeviceCount"]
    if data.get("ConnectedDeviceCount") is not None:
        out["connected_device_count"] = data["ConnectedDeviceCount"]
    if data.get("ActiveDeviceCount") is not None:
        out["active_device_count"] = data["ActiveDeviceCount"]
    if data.get("SamplingDeviceCount") is not None:
        out["sampling_device_count"] = data["SamplingDeviceCount"]
    return out
