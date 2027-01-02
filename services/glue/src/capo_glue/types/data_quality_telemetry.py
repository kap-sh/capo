"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityTelemetry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_engine
    import capo_glue.types.data_quality_flags_enabled
    import capo_glue.types.name_string
    import capo_glue.types.nullable_double


class DataQualityTelemetry(TypedDict, closed=True):
    vcpu_hours: NotRequired["capo_glue.types.nullable_double.NullableDouble"]
    """<p></p>"""
    flags_enabled: NotRequired[
        "capo_glue.types.data_quality_flags_enabled.DataQualityFlagsEnabled"
    ]
    """<p></p>"""
    library_version: NotRequired["capo_glue.types.name_string.NameString"]
    """<p></p>"""
    spark_version: NotRequired["capo_glue.types.name_string.NameString"]
    """<p></p>"""
    host_runtime_version: NotRequired["capo_glue.types.name_string.NameString"]
    """<p></p>"""
    engine: NotRequired["capo_glue.types.data_quality_engine.DataQualityEngine"]
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityTelemetry) -> dict:
    out: dict = {}
    if "vcpu_hours" in value:
        out["VcpuHours"] = (
            "NaN"
            if value["vcpu_hours"] != value["vcpu_hours"]
            else "Infinity"
            if value["vcpu_hours"] == float("inf")
            else "-Infinity"
            if value["vcpu_hours"] == float("-inf")
            else value["vcpu_hours"]
        )
    if "flags_enabled" in value:
        import capo_glue.types.data_quality_flags_enabled

        out["FlagsEnabled"] = (
            capo_glue.types.data_quality_flags_enabled._serialize_aws_json_1_1(
                value["flags_enabled"]
            )
        )
    if "library_version" in value:
        out["LibraryVersion"] = value["library_version"]
    if "spark_version" in value:
        out["SparkVersion"] = value["spark_version"]
    if "host_runtime_version" in value:
        out["HostRuntimeVersion"] = value["host_runtime_version"]
    if "engine" in value:
        import capo_glue.types.data_quality_engine

        out["Engine"] = capo_glue.types.data_quality_engine._serialize_aws_json_1_1(
            value["engine"]
        )
    return out
