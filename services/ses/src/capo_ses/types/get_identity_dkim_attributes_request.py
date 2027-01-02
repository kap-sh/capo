"""Generated from Smithy shape ``com.amazonaws.ses#GetIdentityDkimAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.identity_list


class GetIdentityDkimAttributesRequest(TypedDict, closed=True):
    identities: "capo_ses.types.identity_list.IdentityList"
    """<p>A list of one or more verified identities - email addresses, domains, or both.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetIdentityDkimAttributesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_ses.types.identity_list

    capo_ses.types.identity_list._serialize_query(
        value["identities"], pairs, f"{key_prefix}Identities"
    )
