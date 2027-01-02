"""Generated from Smithy shape ``com.amazonaws.ses#ListIdentitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.identity_type
    import capo_ses.types.max_items
    import capo_ses.types.next_token


class ListIdentitiesRequest(TypedDict, closed=True):
    identity_type: NotRequired["capo_ses.types.identity_type.IdentityType"]
    """<p>The type of the identities to list. Possible values are "EmailAddress" and "Domain". If this parameter is omitted, then all identities are listed.</p>"""
    next_token: NotRequired["capo_ses.types.next_token.NextToken"]
    """<p>The token to use for pagination.</p>"""
    max_items: NotRequired["capo_ses.types.max_items.MaxItems"]
    """<p>The maximum number of identities per page. Possible values are 1-1000 inclusive.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListIdentitiesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "identity_type" in value:
        import capo_ses.types.identity_type

        capo_ses.types.identity_type._serialize_query(
            value["identity_type"], pairs, f"{key_prefix}IdentityType"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_items" in value:
        pairs.append((f"{key_prefix}MaxItems", str(value["max_items"])))
