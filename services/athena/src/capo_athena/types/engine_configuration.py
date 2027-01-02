"""Generated from Smithy shape ``com.amazonaws.athena#EngineConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.classification_list
    import capo_athena.types.coordinator_dpu_size
    import capo_athena.types.default_executor_dpu_size
    import capo_athena.types.max_concurrent_dpus
    import capo_athena.types.parameters_map


class EngineConfiguration(TypedDict, closed=True):
    coordinator_dpu_size: NotRequired[
        "capo_athena.types.coordinator_dpu_size.CoordinatorDpuSize"
    ]
    """<p>The number of DPUs to use for the coordinator. A coordinator is a special executor that orchestrates processing work and manages other executors in a notebook session. The default is 1.</p>"""
    max_concurrent_dpus: "capo_athena.types.max_concurrent_dpus.MaxConcurrentDpus"
    """<p>The maximum number of DPUs that can run concurrently.</p>"""
    default_executor_dpu_size: NotRequired[
        "capo_athena.types.default_executor_dpu_size.DefaultExecutorDpuSize"
    ]
    """<p>The default number of DPUs to use for executors. An executor is the smallest unit of compute that a notebook session can request from Athena. The default is 1.</p>"""
    additional_configs: NotRequired["capo_athena.types.parameters_map.ParametersMap"]
    """<p>Contains additional notebook engine <code>MAP<string, string></code> parameter mappings in the form of key-value pairs. To specify an Athena notebook that the Jupyter server will download and serve, specify a value for the <a>StartSessionRequest$NotebookVersion</a> field, and then add a key named <code>NotebookId</code> to <code>AdditionalConfigs</code> that has the value of the Athena notebook ID.</p>"""
    spark_properties: NotRequired["capo_athena.types.parameters_map.ParametersMap"]
    """<p>Specifies custom jar files and Spark properties for use cases like cluster encryption, table formats, and general Spark tuning.</p>"""
    classifications: NotRequired[
        "capo_athena.types.classification_list.ClassificationList"
    ]
    """<p>The configuration classifications that can be specified for the engine.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EngineConfiguration) -> dict:
    out: dict = {}
    if "coordinator_dpu_size" in value:
        out["CoordinatorDpuSize"] = value["coordinator_dpu_size"]
    out["MaxConcurrentDpus"] = value.get("max_concurrent_dpus", 20)
    if "default_executor_dpu_size" in value:
        out["DefaultExecutorDpuSize"] = value["default_executor_dpu_size"]
    if "additional_configs" in value:
        import capo_athena.types.parameters_map

        out["AdditionalConfigs"] = capo_athena.types.parameters_map._serialize_json(
            value["additional_configs"]
        )
    if "spark_properties" in value:
        import capo_athena.types.parameters_map

        out["SparkProperties"] = capo_athena.types.parameters_map._serialize_json(
            value["spark_properties"]
        )
    if "classifications" in value:
        import capo_athena.types.classification_list

        out["Classifications"] = capo_athena.types.classification_list._serialize_json(
            value["classifications"]
        )
    return out


def _deserialize_json(data: dict) -> EngineConfiguration:
    out: EngineConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CoordinatorDpuSize") is not None:
        out["coordinator_dpu_size"] = data["CoordinatorDpuSize"]
    if data.get("MaxConcurrentDpus") is not None:
        out["max_concurrent_dpus"] = data["MaxConcurrentDpus"]
    else:
        out["max_concurrent_dpus"] = 20
    if data.get("DefaultExecutorDpuSize") is not None:
        out["default_executor_dpu_size"] = data["DefaultExecutorDpuSize"]
    if data.get("AdditionalConfigs") is not None:
        import capo_athena.types.parameters_map

        out["additional_configs"] = capo_athena.types.parameters_map._deserialize_json(
            data["AdditionalConfigs"]
        )
    if data.get("SparkProperties") is not None:
        import capo_athena.types.parameters_map

        out["spark_properties"] = capo_athena.types.parameters_map._deserialize_json(
            data["SparkProperties"]
        )
    if data.get("Classifications") is not None:
        import capo_athena.types.classification_list

        out["classifications"] = (
            capo_athena.types.classification_list._deserialize_json(
                data["Classifications"]
            )
        )
    return out
