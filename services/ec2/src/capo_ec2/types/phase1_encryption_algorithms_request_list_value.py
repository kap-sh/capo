"""Generated from Smithy shape ``com.amazonaws.ec2#Phase1EncryptionAlgorithmsRequestListValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class Phase1EncryptionAlgorithmsRequestListValue(TypedDict, closed=True):
    value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value for the encryption algorithm.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: Phase1EncryptionAlgorithmsRequestListValue,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))
