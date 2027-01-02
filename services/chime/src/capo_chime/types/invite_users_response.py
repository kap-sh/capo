"""Generated from Smithy shape ``com.amazonaws.chime#InviteUsersResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.invite_list


class InviteUsersResponse(TypedDict, closed=True):
    invites: NotRequired["capo_chime.types.invite_list.InviteList"]
    """<p>The email invitation details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InviteUsersResponse:
    out: InviteUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Invites") is not None:
        import capo_chime.types.invite_list

        out["invites"] = capo_chime.types.invite_list._deserialize_json(data["Invites"])
    return out


def _redact_sensitive(value: InviteUsersResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "invites" in value:
        import capo_chime.types.invite_list

        out["invites"] = capo_chime.types.invite_list._redact_sensitive(
            value["invites"]
        )
    return out
