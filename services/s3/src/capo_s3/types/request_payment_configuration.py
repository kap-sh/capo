"""Generated from Smithy shape ``com.amazonaws.s3#RequestPaymentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.payer


class RequestPaymentConfiguration(TypedDict, closed=True):
    payer: "capo_s3.types.payer.Payer"
    """<p>Specifies who pays for the download and request fees.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: RequestPaymentConfiguration, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.payer

    capo_s3.types.payer._serialize_xml(value["payer"], el, "Payer")
