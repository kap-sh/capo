"""Generated from Smithy shape ``com.amazonaws.mq#BrokerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string
    import capo_mq.types.__timestamp_iso8601
    import capo_mq.types.broker_state
    import capo_mq.types.deployment_mode
    import capo_mq.types.engine_type


class BrokerSummary(TypedDict, closed=True):
    broker_arn: NotRequired["capo_mq.types.__string.__string"]
    """<p>The broker's Amazon Resource Name (ARN).</p>"""
    broker_id: NotRequired["capo_mq.types.__string.__string"]
    """<p>The unique ID that Amazon MQ generates for the broker.</p>"""
    broker_name: NotRequired["capo_mq.types.__string.__string"]
    """<p>The broker's name. This value is unique in your Amazon Web Services account, 1-50 characters long, and containing only letters, numbers, dashes, and underscores, and must not contain white spaces, brackets, wildcard characters, or special characters.</p>"""
    broker_state: NotRequired["capo_mq.types.broker_state.BrokerState"]
    """<p>The broker's status.</p>"""
    created: NotRequired["capo_mq.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The time when the broker was created.</p>"""
    deployment_mode: NotRequired["capo_mq.types.deployment_mode.DeploymentMode"]
    """<p>The broker's deployment mode.</p>"""
    engine_type: NotRequired["capo_mq.types.engine_type.EngineType"]
    """<p>The type of broker engine.</p>"""
    host_instance_type: NotRequired["capo_mq.types.__string.__string"]
    """<p>The broker's instance type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrokerSummary:
    out: BrokerSummary = {}  # type: ignore[typeddict-item]
    if data.get("brokerArn") is not None:
        out["broker_arn"] = data["brokerArn"]
    if data.get("brokerId") is not None:
        out["broker_id"] = data["brokerId"]
    if data.get("brokerName") is not None:
        out["broker_name"] = data["brokerName"]
    if data.get("brokerState") is not None:
        import capo_mq.types.broker_state

        out["broker_state"] = capo_mq.types.broker_state._deserialize_json(
            data["brokerState"]
        )
    if data.get("created") is not None:
        import capo_mq.types.__timestamp_iso8601

        out["created"] = capo_mq.types.__timestamp_iso8601._deserialize_json(
            data["created"]
        )
    if data.get("deploymentMode") is not None:
        import capo_mq.types.deployment_mode

        out["deployment_mode"] = capo_mq.types.deployment_mode._deserialize_json(
            data["deploymentMode"]
        )
    if data.get("engineType") is not None:
        import capo_mq.types.engine_type

        out["engine_type"] = capo_mq.types.engine_type._deserialize_json(
            data["engineType"]
        )
    if data.get("hostInstanceType") is not None:
        out["host_instance_type"] = data["hostInstanceType"]
    return out
