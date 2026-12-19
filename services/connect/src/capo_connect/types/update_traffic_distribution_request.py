"""Generated from Smithy shape ``com.amazonaws.connect#UpdateTrafficDistributionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_config
    import capo_connect.types.channels_config
    import capo_connect.types.sign_in_config
    import capo_connect.types.telephony_config
    import capo_connect.types.traffic_distribution_group_id_or_arn


class UpdateTrafficDistributionRequest(TypedDict, closed=True):
    id: "capo_connect.types.traffic_distribution_group_id_or_arn.TrafficDistributionGroupIdOrArn"
    """<p>The identifier of the traffic distribution group. This can be the ID or the ARN if the API is being called in the Region where the traffic distribution group was created. The ARN must be provided if the call is from the replicated Region. </p>"""
    telephony_config: NotRequired["capo_connect.types.telephony_config.TelephonyConfig"]
    """<p>The distribution of traffic between the instance and its replica(s).</p>"""
    sign_in_config: NotRequired["capo_connect.types.sign_in_config.SignInConfig"]
    """<p>The distribution that determines which Amazon Web Services Regions should be used to sign in agents in to both the instance and its replica(s).</p>"""
    agent_config: NotRequired["capo_connect.types.agent_config.AgentConfig"]
    """<p>The distribution of agents between the instance and its replica(s).</p>"""
    channels_config: NotRequired["capo_connect.types.channels_config.ChannelsConfig"]
    """<p>Specifies the distribution of every channel, including queued callbacks, in one request. If you also include <code>TelephonyConfig</code>, <code>AgentConfig</code>, or <code>SignInConfig</code>, Amazon Connect uses that distribution for its channel and applies <code>ChannelsConfig</code> to the remaining channels.</p> <p>Use <code>ChannelsConfig</code> to shift customer first callbacks between Regions. It doesn't affect agent first callbacks. You can use it only on a default <code>TrafficDistributionGroup</code>. If you call <code>UpdateTrafficDistribution</code> with <code>ChannelsConfig</code> on a non-default <code>TrafficDistributionGroup</code>, you get an <code>InvalidRequestException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateTrafficDistributionRequest) -> dict:
    out: dict = {}
    if "telephony_config" in value:
        import capo_connect.types.telephony_config

        out["TelephonyConfig"] = capo_connect.types.telephony_config.serialize_json(
            value["telephony_config"]
        )
    if "sign_in_config" in value:
        import capo_connect.types.sign_in_config

        out["SignInConfig"] = capo_connect.types.sign_in_config.serialize_json(
            value["sign_in_config"]
        )
    if "agent_config" in value:
        import capo_connect.types.agent_config

        out["AgentConfig"] = capo_connect.types.agent_config.serialize_json(
            value["agent_config"]
        )
    if "channels_config" in value:
        import capo_connect.types.channels_config

        out["ChannelsConfig"] = capo_connect.types.channels_config.serialize_json(
            value["channels_config"]
        )
    return out


def deserialize_json(data: dict) -> UpdateTrafficDistributionRequest:
    out: UpdateTrafficDistributionRequest = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("TelephonyConfig") is not None:
        import capo_connect.types.telephony_config

        out["telephony_config"] = capo_connect.types.telephony_config.deserialize_json(
            data["TelephonyConfig"]
        )
    if data.get("SignInConfig") is not None:
        import capo_connect.types.sign_in_config

        out["sign_in_config"] = capo_connect.types.sign_in_config.deserialize_json(
            data["SignInConfig"]
        )
    if data.get("AgentConfig") is not None:
        import capo_connect.types.agent_config

        out["agent_config"] = capo_connect.types.agent_config.deserialize_json(
            data["AgentConfig"]
        )
    if data.get("ChannelsConfig") is not None:
        import capo_connect.types.channels_config

        out["channels_config"] = capo_connect.types.channels_config.deserialize_json(
            data["ChannelsConfig"]
        )
    return out
