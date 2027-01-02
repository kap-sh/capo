"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeEventsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.configuration_template_name
    import capo_elastic_beanstalk.types.environment_id
    import capo_elastic_beanstalk.types.environment_name
    import capo_elastic_beanstalk.types.event_severity
    import capo_elastic_beanstalk.types.max_records
    import capo_elastic_beanstalk.types.platform_arn
    import capo_elastic_beanstalk.types.request_id
    import capo_elastic_beanstalk.types.time_filter_end
    import capo_elastic_beanstalk.types.time_filter_start
    import capo_elastic_beanstalk.types.token
    import capo_elastic_beanstalk.types.version_label


class DescribeEventsMessage(TypedDict, closed=True):
    application_name: NotRequired[
        "capo_elastic_beanstalk.types.application_name.ApplicationName"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to include only those associated with this application.</p>"""
    version_label: NotRequired[
        "capo_elastic_beanstalk.types.version_label.VersionLabel"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this application version.</p>"""
    template_name: NotRequired[
        "capo_elastic_beanstalk.types.configuration_template_name.ConfigurationTemplateName"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to those that are associated with this environment configuration.</p>"""
    environment_id: NotRequired[
        "capo_elastic_beanstalk.types.environment_id.EnvironmentId"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this environment.</p>"""
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this environment.</p>"""
    platform_arn: NotRequired["capo_elastic_beanstalk.types.platform_arn.PlatformArn"]
    """<p>The ARN of a custom platform version. If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this custom platform version.</p>"""
    request_id: NotRequired["capo_elastic_beanstalk.types.request_id.RequestId"]
    """<p>If specified, Elastic Beanstalk restricts the described events to include only those associated with this request ID.</p>"""
    severity: NotRequired["capo_elastic_beanstalk.types.event_severity.EventSeverity"]
    """<p>If specified, limits the events returned from this call to include only those with the specified severity or higher.</p>"""
    start_time: NotRequired[
        "capo_elastic_beanstalk.types.time_filter_start.TimeFilterStart"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to those that occur on or after this time.</p>"""
    end_time: NotRequired["capo_elastic_beanstalk.types.time_filter_end.TimeFilterEnd"]
    """<p> If specified, Elastic Beanstalk restricts the returned descriptions to those that occur up to, but not including, the <code>EndTime</code>. </p>"""
    max_records: NotRequired["capo_elastic_beanstalk.types.max_records.MaxRecords"]
    """<p>Specifies the maximum number of events that can be returned, beginning with the most recent event.</p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.token.Token"]
    """<p>Pagination token. If specified, the events return the next batch of results.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeEventsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "application_name" in value:
        pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    if "version_label" in value:
        pairs.append((f"{key_prefix}VersionLabel", str(value["version_label"])))
    if "template_name" in value:
        pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
    if "environment_id" in value:
        pairs.append((f"{key_prefix}EnvironmentId", str(value["environment_id"])))
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    if "platform_arn" in value:
        pairs.append((f"{key_prefix}PlatformArn", str(value["platform_arn"])))
    if "request_id" in value:
        pairs.append((f"{key_prefix}RequestId", str(value["request_id"])))
    if "severity" in value:
        import capo_elastic_beanstalk.types.event_severity

        capo_elastic_beanstalk.types.event_severity._serialize_query(
            value["severity"], pairs, f"{key_prefix}Severity"
        )
    if "start_time" in value:
        import capo_elastic_beanstalk.types.time_filter_start

        capo_elastic_beanstalk.types.time_filter_start._serialize_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_elastic_beanstalk.types.time_filter_end

        capo_elastic_beanstalk.types.time_filter_end._serialize_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
