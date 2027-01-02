"""Generated from Smithy shape ``com.amazonaws.emr#Session``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.arn_type
    import capo_emr.types.cluster_id
    import capo_emr.types.configuration_list
    import capo_emr.types.date
    import capo_emr.types.iam_role_arn
    import capo_emr.types.long
    import capo_emr.types.session_id
    import capo_emr.types.session_monitoring_configuration
    import capo_emr.types.session_state
    import capo_emr.types.tag_list
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_max_len256


class Session(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.session_id.SessionId"]
    """<p>The ID of the session.</p>"""
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The ID of the cluster that the session belongs to.</p>"""
    name: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The name of the session, if one was provided at creation time.</p>"""
    arn: NotRequired["capo_emr.types.arn_type.ArnType"]
    """<p>The Amazon Resource Name (ARN) of the session.</p>"""
    state: NotRequired["capo_emr.types.session_state.SessionState"]
    """<p>The current state of the session. Valid values are <code>SUBMITTED</code>, <code>STARTING</code>, <code>STARTED</code>, <code>IDLE</code>, <code>BUSY</code>, <code>TERMINATING</code>, <code>TERMINATED</code>, and <code>FAILED</code>.</p>"""
    state_change_reason: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>A human-readable message describing the most recent state change.</p>"""
    release_label: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The Amazon EMR release label of the cluster that the session is running on.</p>"""
    execution_role_arn: NotRequired["capo_emr.types.iam_role_arn.IAMRoleArn"]
    """<p>The execution role ARN for the session. Amazon EMR uses this role to access Amazon Web Services resources on your behalf during session execution.</p>"""
    account_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The Amazon Web Services account ID that owns the session.</p>"""
    created_at: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time that the session was created.</p>"""
    updated_at: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time that the session was last updated.</p>"""
    started_at: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time that the session entered the <code>STARTED</code> state.</p>"""
    ended_at: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time that the session was terminated or failed.</p>"""
    idle_since: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time that the session last entered the <code>IDLE</code> state.</p>"""
    engine_configurations: NotRequired[
        "capo_emr.types.configuration_list.ConfigurationList"
    ]
    """<p>The configuration overrides for the session. Only runtime configuration overrides are supported.</p>"""
    monitoring_configuration: NotRequired[
        "capo_emr.types.session_monitoring_configuration.SessionMonitoringConfiguration"
    ]
    """<p>The monitoring configuration for the session.</p>"""
    session_idle_timeout_in_minutes: NotRequired["capo_emr.types.long.Long"]
    """<p>The idle timeout, in minutes. If the session is idle for this duration, Amazon EMR automatically terminates it.</p>"""
    server_url: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The Spark Connect server URL for the session. Use this URL with the <code>Credentials</code> returned by <code>GetSessionEndpoint</code> to connect directly to the session over VPC peering.</p>"""
    tags: NotRequired["capo_emr.types.tag_list.TagList"]
    """<p>The tags associated with the session.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Session:
    out: Session = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("State") is not None:
        import capo_emr.types.session_state

        out["state"] = capo_emr.types.session_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateChangeReason") is not None:
        out["state_change_reason"] = data["StateChangeReason"]
    if data.get("ReleaseLabel") is not None:
        out["release_label"] = data["ReleaseLabel"]
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("CreatedAt") is not None:
        import capo_emr.types.date

        out["created_at"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_emr.types.date

        out["updated_at"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("StartedAt") is not None:
        import capo_emr.types.date

        out["started_at"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_emr.types.date

        out["ended_at"] = capo_emr.types.date._deserialize_aws_json_1_1(data["EndedAt"])
    if data.get("IdleSince") is not None:
        import capo_emr.types.date

        out["idle_since"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["IdleSince"]
        )
    if data.get("EngineConfigurations") is not None:
        import capo_emr.types.configuration_list

        out["engine_configurations"] = (
            capo_emr.types.configuration_list._deserialize_aws_json_1_1(
                data["EngineConfigurations"]
            )
        )
    if data.get("MonitoringConfiguration") is not None:
        import capo_emr.types.session_monitoring_configuration

        out["monitoring_configuration"] = (
            capo_emr.types.session_monitoring_configuration._deserialize_aws_json_1_1(
                data["MonitoringConfiguration"]
            )
        )
    if data.get("SessionIdleTimeoutInMinutes") is not None:
        out["session_idle_timeout_in_minutes"] = data["SessionIdleTimeoutInMinutes"]
    if data.get("ServerUrl") is not None:
        out["server_url"] = data["ServerUrl"]
    if data.get("Tags") is not None:
        import capo_emr.types.tag_list

        out["tags"] = capo_emr.types.tag_list._deserialize_aws_json_1_1(data["Tags"])
    return out
