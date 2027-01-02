"""Generated from Smithy shape ``com.amazonaws.ses#DeleteVerifiedEmailAddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.address


class DeleteVerifiedEmailAddressRequest(TypedDict, closed=True):
    email_address: "capo_ses.types.address.Address"
    """<p>An email address to be removed from the list of verified addresses.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteVerifiedEmailAddressRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}EmailAddress", str(value["email_address"])))
