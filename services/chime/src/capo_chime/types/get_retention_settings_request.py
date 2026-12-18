"""Generated from Smithy shape ``com.amazonaws.chime#GetRetentionSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string


class GetRetentionSettingsRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRetentionSettingsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRetentionSettingsRequest:
    out: GetRetentionSettingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    return out
