"""Generated from Smithy shape ``com.amazonaws.lightsail#GetInstancePortStatesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.instance_port_state_list


class GetInstancePortStatesResult(TypedDict, closed=True):
    port_states: NotRequired[
        "capo_lightsail.types.instance_port_state_list.InstancePortStateList"
    ]
    """<p>An array of objects that describe the firewall port states for the specified instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetInstancePortStatesResult:
    out: GetInstancePortStatesResult = {}  # type: ignore[typeddict-item]
    if data.get("portStates") is not None:
        import capo_lightsail.types.instance_port_state_list

        out["port_states"] = (
            capo_lightsail.types.instance_port_state_list._deserialize_aws_json_1_1(
                data["portStates"]
            )
        )
    return out
