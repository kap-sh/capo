"""Generated from Smithy shape ``com.amazonaws.s3#GlacierJobParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.tier


class GlacierJobParameters(TypedDict, closed=True):
    tier: "capo_s3.types.tier.Tier"
    """<p>Retrieval tier at which the restore will be processed.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: GlacierJobParameters, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.tier

    capo_s3.types.tier._serialize_xml(value["tier"], el, "Tier")
