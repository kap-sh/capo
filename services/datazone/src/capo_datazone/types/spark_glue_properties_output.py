"""Generated from Smithy shape ``com.amazonaws.datazone#SparkGluePropertiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.glue_connection_names
    import capo_datazone.types.spark_glue_args


class SparkGluePropertiesOutput(TypedDict, closed=True):
    additional_args: NotRequired["capo_datazone.types.spark_glue_args.SparkGlueArgs"]
    """<p>The additional args in the Spark Amazon Web Services Glue properties. </p>"""
    glue_connection_name: NotRequired["str"]
    """<p>The Amazon Web Services Glue connection name in the Spark Amazon Web Services Glue properties. </p>"""
    glue_connection_names: NotRequired[
        "capo_datazone.types.glue_connection_names.GlueConnectionNames"
    ]
    """<p>The Amazon Web Services Glue connection names in the Spark Amazon Web Services Glue properties.</p>"""
    glue_version: NotRequired["str"]
    """<p>The Amazon Web Services Glue version in the Spark Amazon Web Services Glue properties. </p>"""
    idle_timeout: NotRequired["int"]
    """<p>The idle timeout in the Spark Amazon Web Services Glue properties. </p>"""
    java_virtual_env: NotRequired["str"]
    """<p>The Java virtual env in the Spark Amazon Web Services Glue properties. </p>"""
    number_of_workers: NotRequired["int"]
    """<p>The number of workers in the Spark Amazon Web Services Glue properties. </p>"""
    python_virtual_env: NotRequired["str"]
    """<p>The Python virtual env in the Spark Amazon Web Services Glue properties. </p>"""
    worker_type: NotRequired["str"]
    """<p>The worker type in the Spark Amazon Web Services Glue properties. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SparkGluePropertiesOutput:
    out: SparkGluePropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("additionalArgs") is not None:
        import capo_datazone.types.spark_glue_args

        out["additional_args"] = capo_datazone.types.spark_glue_args._deserialize_json(
            data["additionalArgs"]
        )
    if data.get("glueConnectionName") is not None:
        out["glue_connection_name"] = data["glueConnectionName"]
    if data.get("glueConnectionNames") is not None:
        import capo_datazone.types.glue_connection_names

        out["glue_connection_names"] = (
            capo_datazone.types.glue_connection_names._deserialize_json(
                data["glueConnectionNames"]
            )
        )
    if data.get("glueVersion") is not None:
        out["glue_version"] = data["glueVersion"]
    if data.get("idleTimeout") is not None:
        out["idle_timeout"] = data["idleTimeout"]
    if data.get("javaVirtualEnv") is not None:
        out["java_virtual_env"] = data["javaVirtualEnv"]
    if data.get("numberOfWorkers") is not None:
        out["number_of_workers"] = data["numberOfWorkers"]
    if data.get("pythonVirtualEnv") is not None:
        out["python_virtual_env"] = data["pythonVirtualEnv"]
    if data.get("workerType") is not None:
        out["worker_type"] = data["workerType"]
    return out
