"""Generated from Smithy shape ``com.amazonaws.ec2#BaselineEbsBandwidthMbpsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer


class BaselineEbsBandwidthMbpsRequest(TypedDict, closed=True):
    min: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The minimum baseline bandwidth, in Mbps. To specify no minimum limit, omit this parameter.</p>"""
    max: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum baseline bandwidth, in Mbps. To specify no maximum limit, omit this parameter.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: BaselineEbsBandwidthMbpsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "min" in value:
        pairs.append((f"{key_prefix}Min", str(value["min"])))
    if "max" in value:
        pairs.append((f"{key_prefix}Max", str(value["max"])))


def _deserialize_ec2_query(el: Element) -> BaselineEbsBandwidthMbpsRequest:
    out: BaselineEbsBandwidthMbpsRequest = {}  # type: ignore[typeddict-item]
    child_min = el.find("Min")
    if child_min is not None:
        out["min"] = int(child_min.text or "")
    child_max = el.find("Max")
    if child_max is not None:
        out["max"] = int(child_max.text or "")
    return out
