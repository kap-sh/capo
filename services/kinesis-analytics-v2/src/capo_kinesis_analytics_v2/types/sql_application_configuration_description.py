"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#SqlApplicationConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.input_descriptions
    import capo_kinesis_analytics_v2.types.output_descriptions
    import capo_kinesis_analytics_v2.types.reference_data_source_descriptions


class SqlApplicationConfigurationDescription(TypedDict, closed=True):
    input_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.input_descriptions.InputDescriptions"
    ]
    """<p>The array of <a>InputDescription</a> objects describing the input streams used by the application.</p>"""
    output_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.output_descriptions.OutputDescriptions"
    ]
    """<p>The array of <a>OutputDescription</a> objects describing the destination streams used by the application.</p>"""
    reference_data_source_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.reference_data_source_descriptions.ReferenceDataSourceDescriptions"
    ]
    """<p>The array of <a>ReferenceDataSourceDescription</a> objects describing the reference data sources used by the application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SqlApplicationConfigurationDescription:
    out: SqlApplicationConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("InputDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.input_descriptions

        out["input_descriptions"] = (
            capo_kinesis_analytics_v2.types.input_descriptions._deserialize_aws_json_1_1(
                data["InputDescriptions"]
            )
        )
    if data.get("OutputDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.output_descriptions

        out["output_descriptions"] = (
            capo_kinesis_analytics_v2.types.output_descriptions._deserialize_aws_json_1_1(
                data["OutputDescriptions"]
            )
        )
    if data.get("ReferenceDataSourceDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.reference_data_source_descriptions

        out["reference_data_source_descriptions"] = (
            capo_kinesis_analytics_v2.types.reference_data_source_descriptions._deserialize_aws_json_1_1(
                data["ReferenceDataSourceDescriptions"]
            )
        )
    return out
