"""Generated from Smithy shape ``com.amazonaws.emr#StartSessionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.client_request_token
    import capo_emr.types.cluster_id
    import capo_emr.types.configuration_list
    import capo_emr.types.iam_role_arn
    import capo_emr.types.long
    import capo_emr.types.session_monitoring_configuration
    import capo_emr.types.tag_list
    import capo_emr.types.xml_string_max_len256


class StartSessionInput(TypedDict, closed=True):
    name: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>An optional name for the session.</p>"""
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The ID of the cluster on which to start the session.</p>"""
    execution_role_arn: NotRequired["capo_emr.types.iam_role_arn.IAMRoleArn"]
    """<p>The execution role ARN for the session. Amazon EMR uses this role to access Amazon Web Services resources on your behalf during session execution.</p>"""
    engine_configurations: NotRequired[
        "capo_emr.types.configuration_list.ConfigurationList"
    ]
    """<p>The configuration overrides for the session. Only runtime configuration overrides are supported.</p>"""
    monitoring_configuration: NotRequired[
        "capo_emr.types.session_monitoring_configuration.SessionMonitoringConfiguration"
    ]
    """<p>The monitoring configuration that controls where session logs are published, such as Amazon S3, CloudWatch, or managed logging.</p>"""
    session_idle_timeout_in_minutes: NotRequired["capo_emr.types.long.Long"]
    """<p>The idle timeout, in minutes. If the session is idle for this duration, Amazon EMR EC2 automatically terminates it.</p>"""
    client_request_token: NotRequired[
        "capo_emr.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client request token, the service returns the original response without performing the operation again.</p>"""
    tags: NotRequired["capo_emr.types.tag_list.TagList"]
    """<p>The tags to assign to the session.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartSessionInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "cluster_id" in value:
        out["ClusterId"] = value["cluster_id"]
    if "execution_role_arn" in value:
        out["ExecutionRoleArn"] = value["execution_role_arn"]
    if "engine_configurations" in value:
        import capo_emr.types.configuration_list

        out["EngineConfigurations"] = (
            capo_emr.types.configuration_list._serialize_aws_json_1_1(
                value["engine_configurations"]
            )
        )
    if "monitoring_configuration" in value:
        import capo_emr.types.session_monitoring_configuration

        out["MonitoringConfiguration"] = (
            capo_emr.types.session_monitoring_configuration._serialize_aws_json_1_1(
                value["monitoring_configuration"]
            )
        )
    if "session_idle_timeout_in_minutes" in value:
        out["SessionIdleTimeoutInMinutes"] = value["session_idle_timeout_in_minutes"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "tags" in value:
        import capo_emr.types.tag_list

        out["Tags"] = capo_emr.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out
