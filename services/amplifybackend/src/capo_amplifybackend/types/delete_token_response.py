"""Generated from Smithy shape ``com.amazonaws.amplifybackend#DeleteTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__boolean


class DeleteTokenResponse(TypedDict, closed=True):
    is_success: NotRequired["capo_amplifybackend.types.__boolean.__boolean"]
    """<p>Indicates whether the request succeeded or failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteTokenResponse:
    out: DeleteTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("isSuccess") is not None:
        out["is_success"] = data["isSuccess"]
    return out
