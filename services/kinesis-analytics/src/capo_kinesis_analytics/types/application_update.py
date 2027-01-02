"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#ApplicationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.application_code
    import capo_kinesis_analytics.types.cloud_watch_logging_option_updates
    import capo_kinesis_analytics.types.input_updates
    import capo_kinesis_analytics.types.output_updates
    import capo_kinesis_analytics.types.reference_data_source_updates


class ApplicationUpdate(TypedDict, closed=True):
    input_updates: NotRequired[
        "capo_kinesis_analytics.types.input_updates.InputUpdates"
    ]
    """<p>Describes application input configuration updates.</p>"""
    application_code_update: NotRequired[
        "capo_kinesis_analytics.types.application_code.ApplicationCode"
    ]
    """<p>Describes application code updates.</p>"""
    output_updates: NotRequired[
        "capo_kinesis_analytics.types.output_updates.OutputUpdates"
    ]
    """<p>Describes application output configuration updates.</p>"""
    reference_data_source_updates: NotRequired[
        "capo_kinesis_analytics.types.reference_data_source_updates.ReferenceDataSourceUpdates"
    ]
    """<p>Describes application reference data source updates.</p>"""
    cloud_watch_logging_option_updates: NotRequired[
        "capo_kinesis_analytics.types.cloud_watch_logging_option_updates.CloudWatchLoggingOptionUpdates"
    ]
    """<p>Describes application CloudWatch logging option updates.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationUpdate) -> dict:
    out: dict = {}
    if "input_updates" in value:
        import capo_kinesis_analytics.types.input_updates

        out["InputUpdates"] = (
            capo_kinesis_analytics.types.input_updates._serialize_aws_json_1_1(
                value["input_updates"]
            )
        )
    if "application_code_update" in value:
        out["ApplicationCodeUpdate"] = value["application_code_update"]
    if "output_updates" in value:
        import capo_kinesis_analytics.types.output_updates

        out["OutputUpdates"] = (
            capo_kinesis_analytics.types.output_updates._serialize_aws_json_1_1(
                value["output_updates"]
            )
        )
    if "reference_data_source_updates" in value:
        import capo_kinesis_analytics.types.reference_data_source_updates

        out["ReferenceDataSourceUpdates"] = (
            capo_kinesis_analytics.types.reference_data_source_updates._serialize_aws_json_1_1(
                value["reference_data_source_updates"]
            )
        )
    if "cloud_watch_logging_option_updates" in value:
        import capo_kinesis_analytics.types.cloud_watch_logging_option_updates

        out["CloudWatchLoggingOptionUpdates"] = (
            capo_kinesis_analytics.types.cloud_watch_logging_option_updates._serialize_aws_json_1_1(
                value["cloud_watch_logging_option_updates"]
            )
        )
    return out
