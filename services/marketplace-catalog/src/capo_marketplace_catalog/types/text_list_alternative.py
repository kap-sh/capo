"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#TextListAlternative``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.field_text_list
    import capo_marketplace_catalog.types.rationale


class TextListAlternative(TypedDict, closed=True):
    value: "capo_marketplace_catalog.types.field_text_list.FieldTextList"
    """<p>The proposed list of text values. The list has 1–15 items.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this alternative is recommended.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TextListAlternative) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.field_text_list

    out["Value"] = capo_marketplace_catalog.types.field_text_list.serialize_json(
        value["value"]
    )
    out["Rationale"] = value["rationale"]
    return out


def deserialize_json(data: dict) -> TextListAlternative:
    out: TextListAlternative = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_marketplace_catalog.types.field_text_list

        out["value"] = capo_marketplace_catalog.types.field_text_list.deserialize_json(
            data["Value"]
        )
    else:
        out["value"] = []
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
