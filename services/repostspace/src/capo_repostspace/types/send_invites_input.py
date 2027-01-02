"""Generated from Smithy shape ``com.amazonaws.repostspace#SendInvitesInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_repostspace.types.accessor_id_list
    import capo_repostspace.types.invite_body
    import capo_repostspace.types.invite_title
    import capo_repostspace.types.space_id


class SendInvitesInput(TypedDict, closed=True):
    space_id: "capo_repostspace.types.space_id.SpaceId"
    """<p>The ID of the private re:Post.</p>"""
    accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList"
    """<p>The array of identifiers for the users and groups.</p>"""
    title: "capo_repostspace.types.invite_title.InviteTitle"
    """<p>The title of the invite.</p>"""
    body: "capo_repostspace.types.invite_body.InviteBody"
    """<p>The body of the invite.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendInvitesInput) -> dict:
    out: dict = {}
    import capo_repostspace.types.accessor_id_list

    out["accessorIds"] = capo_repostspace.types.accessor_id_list._serialize_json(
        value["accessor_ids"]
    )
    out["title"] = value["title"]
    out["body"] = value["body"]
    return out


def _redact_sensitive(value: SendInvitesInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
