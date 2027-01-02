"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorPortRangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer


class TrafficMirrorPortRangeRequest(TypedDict, closed=True):
    from_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The first port in the Traffic Mirror port range. This applies to the TCP and UDP protocols.</p>"""
    to_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The last port in the Traffic Mirror port range. This applies to the TCP and UDP protocols.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TrafficMirrorPortRangeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "from_port" in value:
        pairs.append((f"{key_prefix}FromPort", str(value["from_port"])))
    if "to_port" in value:
        pairs.append((f"{key_prefix}ToPort", str(value["to_port"])))
