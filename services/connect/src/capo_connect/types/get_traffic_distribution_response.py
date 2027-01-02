"""Generated from Smithy shape ``com.amazonaws.connect#GetTrafficDistributionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.acgr_traffic_distribution_group_arn
    import capo_connect.types.acgr_traffic_distribution_group_id
    import capo_connect.types.agent_config
    import capo_connect.types.channels_config
    import capo_connect.types.sign_in_config
    import capo_connect.types.telephony_config
    import capo_connect.types.timestamp


class GetTrafficDistributionResponse(TypedDict, closed=True):
    telephony_config: NotRequired["capo_connect.types.telephony_config.TelephonyConfig"]
    """<p>The distribution of traffic between the instance and its replicas.</p>"""
    id: NotRequired[
        "capo_connect.types.acgr_traffic_distribution_group_id.ACGRTrafficDistributionGroupId"
    ]
    """<p>The identifier of the traffic distribution group. This can be the ID or the ARN if the API is being called in the Region where the traffic distribution group was created. The ARN must be provided if the call is from the replicated Region.</p>"""
    arn: NotRequired[
        "capo_connect.types.acgr_traffic_distribution_group_arn.ACGRTrafficDistributionGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the traffic distribution group.</p>"""
    sign_in_config: NotRequired["capo_connect.types.sign_in_config.SignInConfig"]
    """<p>The distribution that determines which Amazon Web Services Regions should be used to sign in agents in to both the instance and its replica(s).</p>"""
    agent_config: NotRequired["capo_connect.types.agent_config.AgentConfig"]
    """<p>The distribution of agents between the instance and its replica(s).</p>"""
    channels_config: NotRequired["capo_connect.types.channels_config.ChannelsConfig"]
    """<p>The Amazon Web Services Regions that are enabled for all channels, including queued callbacks.</p>"""
    last_failover_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of the most recent failover for the traffic distribution group. This value is updated each time <code>UpdateTrafficDistribution</code> is called to change the traffic distribution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTrafficDistributionResponse:
    out: GetTrafficDistributionResponse = {}  # type: ignore[typeddict-item]
    if data.get("TelephonyConfig") is not None:
        import capo_connect.types.telephony_config

        out["telephony_config"] = capo_connect.types.telephony_config._deserialize_json(
            data["TelephonyConfig"]
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("SignInConfig") is not None:
        import capo_connect.types.sign_in_config

        out["sign_in_config"] = capo_connect.types.sign_in_config._deserialize_json(
            data["SignInConfig"]
        )
    if data.get("AgentConfig") is not None:
        import capo_connect.types.agent_config

        out["agent_config"] = capo_connect.types.agent_config._deserialize_json(
            data["AgentConfig"]
        )
    if data.get("ChannelsConfig") is not None:
        import capo_connect.types.channels_config

        out["channels_config"] = capo_connect.types.channels_config._deserialize_json(
            data["ChannelsConfig"]
        )
    if data.get("LastFailoverTime") is not None:
        import capo_connect.types.timestamp

        out["last_failover_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastFailoverTime"]
        )
    return out
