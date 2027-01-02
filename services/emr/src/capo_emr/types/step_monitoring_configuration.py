"""Generated from Smithy shape ``com.amazonaws.emr#StepMonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.s3_monitoring_configuration


class StepMonitoringConfiguration(TypedDict, closed=True):
    s3_monitoring_configuration: NotRequired[
        "capo_emr.types.s3_monitoring_configuration.S3MonitoringConfiguration"
    ]
    """<p>The Amazon S3 configuration for monitoring log publishing. You can configure your step to send log information to Amazon S3. When it's specified, it takes precedence over the cluster's logging configuration. If you don't specify this configuration entirely, or omit individual fields, EMR falls back to cluster-level logging behavior. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepMonitoringConfiguration) -> dict:
    out: dict = {}
    if "s3_monitoring_configuration" in value:
        import capo_emr.types.s3_monitoring_configuration

        out["S3MonitoringConfiguration"] = (
            capo_emr.types.s3_monitoring_configuration._serialize_aws_json_1_1(
                value["s3_monitoring_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> StepMonitoringConfiguration:
    out: StepMonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3MonitoringConfiguration") is not None:
        import capo_emr.types.s3_monitoring_configuration

        out["s3_monitoring_configuration"] = (
            capo_emr.types.s3_monitoring_configuration._deserialize_aws_json_1_1(
                data["S3MonitoringConfiguration"]
            )
        )
    return out
