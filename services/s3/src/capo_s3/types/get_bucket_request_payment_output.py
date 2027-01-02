"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketRequestPaymentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.payer


class GetBucketRequestPaymentOutput(TypedDict, closed=True):
    payer: NotRequired["capo_s3.types.payer.Payer"]
    """<p>Specifies who pays for the download and request fees.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketRequestPaymentOutput:
    out: GetBucketRequestPaymentOutput = {}  # type: ignore[typeddict-item]
    child_payer = el.find("Payer")
    if child_payer is not None:
        import capo_s3.types.payer

        out["payer"] = capo_s3.types.payer._deserialize_xml(child_payer)
    return out
