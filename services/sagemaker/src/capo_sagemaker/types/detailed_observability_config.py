"""Generated from Smithy shape ``com.amazonaws.sagemaker#DetailedObservabilityConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.dcgm_metrics
    import capo_sagemaker.types.host_metrics
    import capo_sagemaker.types.nccl_metrics
    import capo_sagemaker.types.network_metrics


class DetailedObservabilityConfig(TypedDict, closed=True):
    dcgm_metrics: NotRequired["capo_sagemaker.types.dcgm_metrics.DcgmMetrics"]
    """<p>The configuration for NVIDIA GPU metrics, which SageMaker collects with NVIDIA Data Center GPU Manager (DCGM). The training job must use an instance type with NVIDIA GPUs.</p>"""
    host_metrics: NotRequired["capo_sagemaker.types.host_metrics.HostMetrics"]
    """<p>The configuration for host metrics, such as CPU, memory, and disk I/O. Available on any instance type.</p>"""
    nccl_metrics: NotRequired["capo_sagemaker.types.nccl_metrics.NcclMetrics"]
    """<p>The configuration for NVIDIA Collective Communications Library (NCCL) metrics. The training job must use an instance type with NVIDIA GPUs.</p>"""
    network_metrics: NotRequired["capo_sagemaker.types.network_metrics.NetworkMetrics"]
    """<p>The configuration for Elastic Fabric Adapter (EFA) network metrics. The training job must use an instance type that supports EFA.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetailedObservabilityConfig) -> dict:
    out: dict = {}
    if "dcgm_metrics" in value:
        import capo_sagemaker.types.dcgm_metrics

        out["DcgmMetrics"] = capo_sagemaker.types.dcgm_metrics._serialize_aws_json_1_1(
            value["dcgm_metrics"]
        )
    if "host_metrics" in value:
        import capo_sagemaker.types.host_metrics

        out["HostMetrics"] = capo_sagemaker.types.host_metrics._serialize_aws_json_1_1(
            value["host_metrics"]
        )
    if "nccl_metrics" in value:
        import capo_sagemaker.types.nccl_metrics

        out["NcclMetrics"] = capo_sagemaker.types.nccl_metrics._serialize_aws_json_1_1(
            value["nccl_metrics"]
        )
    if "network_metrics" in value:
        import capo_sagemaker.types.network_metrics

        out["NetworkMetrics"] = (
            capo_sagemaker.types.network_metrics._serialize_aws_json_1_1(
                value["network_metrics"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DetailedObservabilityConfig:
    out: DetailedObservabilityConfig = {}  # type: ignore[typeddict-item]
    if data.get("DcgmMetrics") is not None:
        import capo_sagemaker.types.dcgm_metrics

        out["dcgm_metrics"] = (
            capo_sagemaker.types.dcgm_metrics._deserialize_aws_json_1_1(
                data["DcgmMetrics"]
            )
        )
    if data.get("HostMetrics") is not None:
        import capo_sagemaker.types.host_metrics

        out["host_metrics"] = (
            capo_sagemaker.types.host_metrics._deserialize_aws_json_1_1(
                data["HostMetrics"]
            )
        )
    if data.get("NcclMetrics") is not None:
        import capo_sagemaker.types.nccl_metrics

        out["nccl_metrics"] = (
            capo_sagemaker.types.nccl_metrics._deserialize_aws_json_1_1(
                data["NcclMetrics"]
            )
        )
    if data.get("NetworkMetrics") is not None:
        import capo_sagemaker.types.network_metrics

        out["network_metrics"] = (
            capo_sagemaker.types.network_metrics._deserialize_aws_json_1_1(
                data["NetworkMetrics"]
            )
        )
    return out
