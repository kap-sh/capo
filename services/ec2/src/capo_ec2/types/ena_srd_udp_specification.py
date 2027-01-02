"""Generated from Smithy shape ``com.amazonaws.ec2#EnaSrdUdpSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class EnaSrdUdpSpecification(TypedDict, closed=True):
    ena_srd_udp_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether UDP traffic to and from the instance uses ENA Express. To specify this setting, you must first enable ENA Express.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: EnaSrdUdpSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ena_srd_udp_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}EnaSrdUdpEnabled",
                "true" if value["ena_srd_udp_enabled"] else "false",
            )
        )
