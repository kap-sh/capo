"""Generated from Smithy shape ``com.amazonaws.macie2#CreateCustomDataIdentifierResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class CreateCustomDataIdentifierResponse(TypedDict, closed=True):
    custom_data_identifier_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the custom data identifier that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCustomDataIdentifierResponse:
    out: CreateCustomDataIdentifierResponse = {}  # type: ignore[typeddict-item]
    if data.get("customDataIdentifierId") is not None:
        out["custom_data_identifier_id"] = data["customDataIdentifierId"]
    return out
