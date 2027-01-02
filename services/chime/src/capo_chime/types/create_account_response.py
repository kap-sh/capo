"""Generated from Smithy shape ``com.amazonaws.chime#CreateAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.account


class CreateAccountResponse(TypedDict, closed=True):
    account: NotRequired["capo_chime.types.account.Account"]
    """<p>The Amazon Chime account details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAccountResponse:
    out: CreateAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("Account") is not None:
        import capo_chime.types.account

        out["account"] = capo_chime.types.account._deserialize_json(data["Account"])
    return out
