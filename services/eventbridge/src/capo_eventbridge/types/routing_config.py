"""Generated from Smithy shape ``com.amazonaws.eventbridge#RoutingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_eventbridge.errors import DeserializationError

if TYPE_CHECKING:
    import capo_eventbridge.types.failover_config


class RoutingConfig(TypedDict, closed=True):
    failover_config: "capo_eventbridge.types.failover_config.FailoverConfig"
    """<p>The failover configuration for an endpoint. This includes what triggers failover and what happens when it's triggered.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RoutingConfig) -> dict:
    out: dict = {}
    import capo_eventbridge.types.failover_config

    out["FailoverConfig"] = (
        capo_eventbridge.types.failover_config._serialize_aws_json_1_1(
            value["failover_config"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RoutingConfig:
    out: RoutingConfig = {}  # type: ignore[typeddict-item]
    if data.get("FailoverConfig") is not None:
        import capo_eventbridge.types.failover_config

        out["failover_config"] = (
            capo_eventbridge.types.failover_config._deserialize_aws_json_1_1(
                data["FailoverConfig"]
            )
        )
    else:
        raise DeserializationError("RoutingConfig.failover_config required")
    return out
