"""Generated from Smithy shape ``com.amazonaws.appflow#ZendeskMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.o_auth_scope_list


class ZendeskMetadata(TypedDict, closed=True):
    o_auth_scopes: NotRequired["capo_appflow.types.o_auth_scope_list.OAuthScopeList"]
    """<p> The desired authorization scope for the Zendesk account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ZendeskMetadata:
    out: ZendeskMetadata = {}  # type: ignore[typeddict-item]
    if data.get("oAuthScopes") is not None:
        import capo_appflow.types.o_auth_scope_list

        out["o_auth_scopes"] = capo_appflow.types.o_auth_scope_list._deserialize_json(
            data["oAuthScopes"]
        )
    return out
