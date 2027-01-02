"""Generated from Smithy shape ``com.amazonaws.ec2#RequestFilterPortRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.port


class RequestFilterPortRange(TypedDict, closed=True):
    from_port: NotRequired["capo_ec2.types.port.Port"]
    """<p>The first port in the range.</p>"""
    to_port: NotRequired["capo_ec2.types.port.Port"]
    """<p>The last port in the range.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RequestFilterPortRange, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "from_port" in value:
        pairs.append((f"{key_prefix}FromPort", str(value["from_port"])))
    if "to_port" in value:
        pairs.append((f"{key_prefix}ToPort", str(value["to_port"])))
