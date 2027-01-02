"""Generated from Smithy shape ``com.amazonaws.ses#VerifyEmailIdentityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.address


class VerifyEmailIdentityRequest(TypedDict, closed=True):
    email_address: "capo_ses.types.address.Address"
    """<p>The email address to be verified.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: VerifyEmailIdentityRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}EmailAddress", str(value["email_address"])))
