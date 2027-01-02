"""Generated from Smithy shape ``com.amazonaws.connect#ListSecurityKeysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.security_keys_list


class ListSecurityKeysResponse(TypedDict, closed=True):
    security_keys: NotRequired["capo_connect.types.security_keys_list.SecurityKeysList"]
    """<p>The security keys.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityKeysResponse:
    out: ListSecurityKeysResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityKeys") is not None:
        import capo_connect.types.security_keys_list

        out["security_keys"] = capo_connect.types.security_keys_list._deserialize_json(
            data["SecurityKeys"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
