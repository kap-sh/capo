"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#AddApplicationReferenceDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.reference_data_source_descriptions
    import capo_kinesis_analytics_v2.types.resource_arn


class AddApplicationReferenceDataSourceResponse(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
    ]
    """<p>The application Amazon Resource Name (ARN).</p>"""
    application_version_id: NotRequired[
        "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
    ]
    """<p>The updated application version ID. Kinesis Data Analytics increments this ID when the application is updated.</p>"""
    reference_data_source_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.reference_data_source_descriptions.ReferenceDataSourceDescriptions"
    ]
    """<p>Describes reference data sources configured for the application. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddApplicationReferenceDataSourceResponse:
    out: AddApplicationReferenceDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationARN") is not None:
        out["application_arn"] = data["ApplicationARN"]
    if data.get("ApplicationVersionId") is not None:
        out["application_version_id"] = data["ApplicationVersionId"]
    if data.get("ReferenceDataSourceDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.reference_data_source_descriptions

        out["reference_data_source_descriptions"] = (
            capo_kinesis_analytics_v2.types.reference_data_source_descriptions._deserialize_aws_json_1_1(
                data["ReferenceDataSourceDescriptions"]
            )
        )
    return out
