"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingDestinationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.port_number
    import capo_global_accelerator.types.protocols


class CustomRoutingDestinationDescription(TypedDict, closed=True):
    from_port: NotRequired["capo_global_accelerator.types.port_number.PortNumber"]
    """<p>The first port, inclusive, in the range of ports for the endpoint group that is associated with a custom routing accelerator.</p>"""
    to_port: NotRequired["capo_global_accelerator.types.port_number.PortNumber"]
    """<p>The last port, inclusive, in the range of ports for the endpoint group that is associated with a custom routing accelerator.</p>"""
    protocols: NotRequired["capo_global_accelerator.types.protocols.Protocols"]
    """<p>The protocol for the endpoint group that is associated with a custom routing accelerator. The protocol can be either TCP or UDP.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomRoutingDestinationDescription:
    out: CustomRoutingDestinationDescription = {}  # type: ignore[typeddict-item]
    if data.get("FromPort") is not None:
        out["from_port"] = data["FromPort"]
    if data.get("ToPort") is not None:
        out["to_port"] = data["ToPort"]
    if data.get("Protocols") is not None:
        import capo_global_accelerator.types.protocols

        out["protocols"] = (
            capo_global_accelerator.types.protocols._deserialize_aws_json_1_1(
                data["Protocols"]
            )
        )
    return out
