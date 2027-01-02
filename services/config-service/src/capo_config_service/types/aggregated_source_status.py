"""Generated from Smithy shape ``com.amazonaws.configservice#AggregatedSourceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregated_source_status_type
    import capo_config_service.types.aggregated_source_type
    import capo_config_service.types.aws_region
    import capo_config_service.types.date
    import capo_config_service.types.string


class AggregatedSourceStatus(TypedDict, closed=True):
    source_id: NotRequired["capo_config_service.types.string.String"]
    """<p>The source account ID or an organization.</p>"""
    source_type: NotRequired[
        "capo_config_service.types.aggregated_source_type.AggregatedSourceType"
    ]
    """<p>The source account or an organization.</p>"""
    aws_region: NotRequired["capo_config_service.types.aws_region.AwsRegion"]
    """<p>The region authorized to collect aggregated data.</p>"""
    last_update_status: NotRequired[
        "capo_config_service.types.aggregated_source_status_type.AggregatedSourceStatusType"
    ]
    """<p>Filters the last updated status type.</p> <ul> <li> <p>Valid value FAILED indicates errors while moving data.</p> </li> <li> <p>Valid value SUCCEEDED indicates the data was successfully moved.</p> </li> <li> <p>Valid value OUTDATED indicates the data is not the most recent.</p> </li> </ul>"""
    last_update_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time of the last update.</p>"""
    last_error_code: NotRequired["capo_config_service.types.string.String"]
    """<p>The error code that Config returned when the source account aggregation last failed.</p>"""
    last_error_message: NotRequired["capo_config_service.types.string.String"]
    """<p>The message indicating that the source account aggregation failed due to an error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregatedSourceStatus:
    out: AggregatedSourceStatus = {}  # type: ignore[typeddict-item]
    if data.get("SourceId") is not None:
        out["source_id"] = data["SourceId"]
    if data.get("SourceType") is not None:
        import capo_config_service.types.aggregated_source_type

        out["source_type"] = (
            capo_config_service.types.aggregated_source_type._deserialize_aws_json_1_1(
                data["SourceType"]
            )
        )
    if data.get("AwsRegion") is not None:
        out["aws_region"] = data["AwsRegion"]
    if data.get("LastUpdateStatus") is not None:
        import capo_config_service.types.aggregated_source_status_type

        out["last_update_status"] = (
            capo_config_service.types.aggregated_source_status_type._deserialize_aws_json_1_1(
                data["LastUpdateStatus"]
            )
        )
    if data.get("LastUpdateTime") is not None:
        import capo_config_service.types.date

        out["last_update_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastUpdateTime"]
            )
        )
    if data.get("LastErrorCode") is not None:
        out["last_error_code"] = data["LastErrorCode"]
    if data.get("LastErrorMessage") is not None:
        out["last_error_message"] = data["LastErrorMessage"]
    return out
