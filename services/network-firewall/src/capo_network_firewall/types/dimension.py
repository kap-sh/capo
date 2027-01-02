"""Generated from Smithy shape ``com.amazonaws.networkfirewall#Dimension``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.dimension_value


class Dimension(TypedDict, closed=True):
    value: "capo_network_firewall.types.dimension_value.DimensionValue"
    """<p>The value to use in the custom metric dimension.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Dimension) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> Dimension:
    out: Dimension = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Dimension) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    return out


def _deserialize_cbor(data: dict) -> Dimension:
    out: Dimension = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out
