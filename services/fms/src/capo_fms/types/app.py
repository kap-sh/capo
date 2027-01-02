"""Generated from Smithy shape ``com.amazonaws.fms#App``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fms.types.ip_port_number
    import capo_fms.types.protocol
    import capo_fms.types.resource_name


class App(TypedDict, closed=True):
    app_name: "capo_fms.types.resource_name.ResourceName"
    """<p>The application's name.</p>"""
    protocol: "capo_fms.types.protocol.Protocol"
    """<p>The IP protocol name or number. The name can be one of <code>tcp</code>, <code>udp</code>, or <code>icmp</code>. For information on possible numbers, see <a href="https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml">Protocol Numbers</a>.</p>"""
    port: "capo_fms.types.ip_port_number.IPPortNumber"
    """<p>The application's port number, for example <code>80</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: App) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["Protocol"] = value["protocol"]
    out["Port"] = value["port"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> App:
    out: App = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("Protocol") is not None:
        out["protocol"] = data["Protocol"]
    else:
        out["protocol"] = ""
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    else:
        out["port"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: App) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["Protocol"] = value["protocol"]
    out["Port"] = value["port"]
    return out


def _deserialize_cbor(data: dict) -> App:
    out: App = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("Protocol") is not None:
        out["protocol"] = data["Protocol"]
    else:
        out["protocol"] = ""
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    else:
        out["port"] = 0
    return out
