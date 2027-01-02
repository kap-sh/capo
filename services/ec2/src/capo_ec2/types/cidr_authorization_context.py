"""Generated from Smithy shape ``com.amazonaws.ec2#CidrAuthorizationContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class CidrAuthorizationContext(TypedDict, closed=True):
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>The plain-text authorization message for the prefix and account.</p>"""
    signature: NotRequired["capo_ec2.types.string.String"]
    """<p>The signed authorization message for the prefix and account.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CidrAuthorizationContext, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "message" in value:
        pairs.append((f"{key_prefix}Message", str(value["message"])))
    if "signature" in value:
        pairs.append((f"{key_prefix}Signature", str(value["signature"])))
