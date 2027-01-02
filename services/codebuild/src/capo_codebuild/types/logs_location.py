"""Generated from Smithy shape ``com.amazonaws.codebuild#LogsLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.cloud_watch_logs_config
    import capo_codebuild.types.s3_logs_config
    import capo_codebuild.types.string


class LogsLocation(TypedDict, closed=True):
    group_name: NotRequired["capo_codebuild.types.string.String"]
    """<p>The name of the CloudWatch Logs group for the build logs.</p>"""
    stream_name: NotRequired["capo_codebuild.types.string.String"]
    """<p>The name of the CloudWatch Logs stream for the build logs.</p>"""
    deep_link: NotRequired["capo_codebuild.types.string.String"]
    """<p>The URL to an individual build log in CloudWatch Logs. The log stream is created during the PROVISIONING phase of a build and the <code>deeplink</code> will not be valid until it is created.</p>"""
    s3_deep_link: NotRequired["capo_codebuild.types.string.String"]
    """<p> The URL to a build log in an S3 bucket. </p>"""
    cloud_watch_logs_arn: NotRequired["capo_codebuild.types.string.String"]
    """<p>The ARN of the CloudWatch Logs stream for a build execution. Its format is <code>arn:${Partition}:logs:${Region}:${Account}:log-group:${LogGroupName}:log-stream:${LogStreamName}</code>. The CloudWatch Logs stream is created during the PROVISIONING phase of a build and the ARN will not be valid until it is created. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatchlogs.html#amazoncloudwatchlogs-resources-for-iam-policies">Resources Defined by CloudWatch Logs</a>.</p>"""
    s3_logs_arn: NotRequired["capo_codebuild.types.string.String"]
    """<p> The ARN of S3 logs for a build project. Its format is <code>arn:${Partition}:s3:::${BucketName}/${ObjectName}</code>. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazons3.html#amazons3-resources-for-iam-policies">Resources Defined by Amazon S3</a>. </p>"""
    cloud_watch_logs: NotRequired[
        "capo_codebuild.types.cloud_watch_logs_config.CloudWatchLogsConfig"
    ]
    """<p> Information about CloudWatch Logs for a build project. </p>"""
    s3_logs: NotRequired["capo_codebuild.types.s3_logs_config.S3LogsConfig"]
    """<p> Information about S3 logs for a build project. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LogsLocation:
    out: LogsLocation = {}  # type: ignore[typeddict-item]
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    if data.get("streamName") is not None:
        out["stream_name"] = data["streamName"]
    if data.get("deepLink") is not None:
        out["deep_link"] = data["deepLink"]
    if data.get("s3DeepLink") is not None:
        out["s3_deep_link"] = data["s3DeepLink"]
    if data.get("cloudWatchLogsArn") is not None:
        out["cloud_watch_logs_arn"] = data["cloudWatchLogsArn"]
    if data.get("s3LogsArn") is not None:
        out["s3_logs_arn"] = data["s3LogsArn"]
    if data.get("cloudWatchLogs") is not None:
        import capo_codebuild.types.cloud_watch_logs_config

        out["cloud_watch_logs"] = (
            capo_codebuild.types.cloud_watch_logs_config._deserialize_aws_json_1_1(
                data["cloudWatchLogs"]
            )
        )
    if data.get("s3Logs") is not None:
        import capo_codebuild.types.s3_logs_config

        out["s3_logs"] = capo_codebuild.types.s3_logs_config._deserialize_aws_json_1_1(
            data["s3Logs"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LogsLocation:
    out: LogsLocation = {}  # type: ignore[typeddict-item]
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    if data.get("streamName") is not None:
        out["stream_name"] = data["streamName"]
    if data.get("deepLink") is not None:
        out["deep_link"] = data["deepLink"]
    if data.get("s3DeepLink") is not None:
        out["s3_deep_link"] = data["s3DeepLink"]
    if data.get("cloudWatchLogsArn") is not None:
        out["cloud_watch_logs_arn"] = data["cloudWatchLogsArn"]
    if data.get("s3LogsArn") is not None:
        out["s3_logs_arn"] = data["s3LogsArn"]
    if data.get("cloudWatchLogs") is not None:
        import capo_codebuild.types.cloud_watch_logs_config

        out["cloud_watch_logs"] = (
            capo_codebuild.types.cloud_watch_logs_config._deserialize_cbor(
                data["cloudWatchLogs"]
            )
        )
    if data.get("s3Logs") is not None:
        import capo_codebuild.types.s3_logs_config

        out["s3_logs"] = capo_codebuild.types.s3_logs_config._deserialize_cbor(
            data["s3Logs"]
        )
    return out
