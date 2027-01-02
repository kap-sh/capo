"""Generated from Smithy shape ``com.amazonaws.networkfirewall#PublishMetricAction``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.dimensions


class PublishMetricAction(TypedDict, closed=True):
    dimensions: "capo_network_firewall.types.dimensions.Dimensions"
    """<p></p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PublishMetricAction) -> dict:
    out: dict = {}
    import capo_network_firewall.types.dimensions

    out["Dimensions"] = capo_network_firewall.types.dimensions._serialize_aws_json_1_0(
        value["dimensions"]
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> PublishMetricAction:
    out: PublishMetricAction = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_network_firewall.types.dimensions

        out["dimensions"] = (
            capo_network_firewall.types.dimensions._deserialize_aws_json_1_0(
                data["Dimensions"]
            )
        )
    else:
        out["dimensions"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PublishMetricAction) -> dict:
    out: dict = {}
    import capo_network_firewall.types.dimensions

    out["Dimensions"] = capo_network_firewall.types.dimensions._serialize_cbor(
        value["dimensions"]
    )
    return out


def _deserialize_cbor(data: dict) -> PublishMetricAction:
    out: PublishMetricAction = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_network_firewall.types.dimensions

        out["dimensions"] = capo_network_firewall.types.dimensions._deserialize_cbor(
            data["Dimensions"]
        )
    else:
        out["dimensions"] = []
    return out
