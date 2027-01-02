"""Generated from Smithy shape ``com.amazonaws.ec2#DirectoryServiceAuthenticationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class DirectoryServiceAuthenticationRequest(TypedDict, closed=True):
    directory_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Active Directory to be used for authentication.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DirectoryServiceAuthenticationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "directory_id" in value:
        pairs.append((f"{key_prefix}DirectoryId", str(value["directory_id"])))
