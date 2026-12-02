"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#TextAlternative``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.field_text
    import capo_marketplace_catalog.types.rationale


class TextAlternative(TypedDict, closed=True):
    value: "capo_marketplace_catalog.types.field_text.FieldText"
    """<p>The proposed text. The limit of the field itself, such as 255 characters for a title, applies.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this alternative is recommended.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TextAlternative) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    out["Rationale"] = value["rationale"]
    return out


def deserialize_json(data: dict) -> TextAlternative:
    out: TextAlternative = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
