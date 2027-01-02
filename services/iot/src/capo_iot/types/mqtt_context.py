"""Generated from Smithy shape ``com.amazonaws.iot#MqttContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mqtt_client_id
    import capo_iot.types.mqtt_password
    import capo_iot.types.mqtt_username


class MqttContext(TypedDict, closed=True):
    username: NotRequired["capo_iot.types.mqtt_username.MqttUsername"]
    """<p>The value of the <code>username</code> key in an MQTT authorization request.</p>"""
    password: NotRequired["capo_iot.types.mqtt_password.MqttPassword"]
    """<p>The value of the <code>password</code> key in an MQTT authorization request.</p>"""
    client_id: NotRequired["capo_iot.types.mqtt_client_id.MqttClientId"]
    """<p>The value of the <code>clientId</code> key in an MQTT authorization request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MqttContext) -> dict:
    out: dict = {}
    if "username" in value:
        out["username"] = value["username"]
    if "password" in value:
        import capo_iot.types.mqtt_password

        out["password"] = capo_iot.types.mqtt_password._serialize_json(
            value["password"]
        )
    if "client_id" in value:
        out["clientId"] = value["client_id"]
    return out
