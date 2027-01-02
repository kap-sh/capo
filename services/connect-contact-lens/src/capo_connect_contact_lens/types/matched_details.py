"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#MatchedDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.category_details
    import capo_connect_contact_lens.types.category_name

MatchedDetails: TypeAlias = dict[
    "capo_connect_contact_lens.types.category_name.CategoryName",
    "capo_connect_contact_lens.types.category_details.CategoryDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MatchedDetails:
    out: MatchedDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_connect_contact_lens.types.category_details

        out[key] = capo_connect_contact_lens.types.category_details._deserialize_json(
            value
        )
    return out
