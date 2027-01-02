"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#AddApplicationReferenceDataSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_name
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.reference_data_source


class AddApplicationReferenceDataSourceRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
    """<p>The name of an existing application.</p>"""
    current_application_version_id: (
        "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
    )
    """<p>The version of the application for which you are adding the reference data source. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned.</p>"""
    reference_data_source: (
        "capo_kinesis_analytics_v2.types.reference_data_source.ReferenceDataSource"
    )
    """<p>The reference data source can be an object in your Amazon S3 bucket. Kinesis Data Analytics reads the object and copies the data into the in-application table that is created. You provide an S3 bucket, object key name, and the resulting in-application table that is created. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddApplicationReferenceDataSourceRequest) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    out["CurrentApplicationVersionId"] = value["current_application_version_id"]
    import capo_kinesis_analytics_v2.types.reference_data_source

    out["ReferenceDataSource"] = (
        capo_kinesis_analytics_v2.types.reference_data_source._serialize_aws_json_1_1(
            value["reference_data_source"]
        )
    )
    return out
