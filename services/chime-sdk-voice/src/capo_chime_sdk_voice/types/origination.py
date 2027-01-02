"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#Origination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.boolean
    import capo_chime_sdk_voice.types.origination_route_list


class Origination(TypedDict, closed=True):
    routes: NotRequired[
        "capo_chime_sdk_voice.types.origination_route_list.OriginationRouteList"
    ]
    """<p>The call distribution properties defined for your SIP hosts. Valid range: Minimum value of 1. Maximum value of 20. This parameter is not required, but you must specify this parameter or <code>Disabled</code>.</p>"""
    disabled: NotRequired["capo_chime_sdk_voice.types.boolean.Boolean"]
    """<p>When origination settings are disabled, inbound calls are not enabled for your Amazon Chime SDK Voice Connector. This parameter is not required, but you must specify this parameter or <code>Routes</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Origination) -> dict:
    out: dict = {}
    if "routes" in value:
        import capo_chime_sdk_voice.types.origination_route_list

        out["Routes"] = (
            capo_chime_sdk_voice.types.origination_route_list._serialize_json(
                value["routes"]
            )
        )
    if "disabled" in value:
        out["Disabled"] = value["disabled"]
    return out


def _deserialize_json(data: dict) -> Origination:
    out: Origination = {}  # type: ignore[typeddict-item]
    if data.get("Routes") is not None:
        import capo_chime_sdk_voice.types.origination_route_list

        out["routes"] = (
            capo_chime_sdk_voice.types.origination_route_list._deserialize_json(
                data["Routes"]
            )
        )
    if data.get("Disabled") is not None:
        out["disabled"] = data["Disabled"]
    return out
