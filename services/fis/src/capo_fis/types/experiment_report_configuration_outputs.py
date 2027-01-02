"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportConfigurationOutputs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_report_configuration_outputs_s3_configuration


class ExperimentReportConfigurationOutputs(TypedDict, closed=True):
    s3_configuration: NotRequired[
        "capo_fis.types.experiment_report_configuration_outputs_s3_configuration.ExperimentReportConfigurationOutputsS3Configuration"
    ]
    """<p>The S3 destination for the experiment report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentReportConfigurationOutputs:
    out: ExperimentReportConfigurationOutputs = {}  # type: ignore[typeddict-item]
    if data.get("s3Configuration") is not None:
        import capo_fis.types.experiment_report_configuration_outputs_s3_configuration

        out["s3_configuration"] = (
            capo_fis.types.experiment_report_configuration_outputs_s3_configuration._deserialize_json(
                data["s3Configuration"]
            )
        )
    return out
