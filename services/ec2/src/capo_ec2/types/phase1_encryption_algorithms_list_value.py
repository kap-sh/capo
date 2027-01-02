"""Generated from Smithy shape ``com.amazonaws.ec2#Phase1EncryptionAlgorithmsListValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class Phase1EncryptionAlgorithmsListValue(TypedDict, closed=True):
    value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value for the encryption algorithm.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Phase1EncryptionAlgorithmsListValue:
    out: Phase1EncryptionAlgorithmsListValue = {}  # type: ignore[typeddict-item]
    child_value = el.find("value")
    if child_value is not None:
        out["value"] = str(child_value.text or "")
    return out
