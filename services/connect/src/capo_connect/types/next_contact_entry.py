"""Generated from Smithy shape ``com.amazonaws.connect#NextContactEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_contact_metadata
    import capo_connect.types.next_contact_type


class NextContactEntry(TypedDict, closed=True):
    type: NotRequired["capo_connect.types.next_contact_type.NextContactType"]
    """<p> The type of the next contact entry. </p>"""
    next_contact_metadata: NotRequired[
        "capo_connect.types.next_contact_metadata.NextContactMetadata"
    ]
    """<p> Metadata for the next contact entry. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NextContactEntry:
    out: NextContactEntry = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_connect.types.next_contact_type

        out["type"] = capo_connect.types.next_contact_type._deserialize_json(
            data["Type"]
        )
    if data.get("NextContactMetadata") is not None:
        import capo_connect.types.next_contact_metadata

        out["next_contact_metadata"] = (
            capo_connect.types.next_contact_metadata._deserialize_json(
                data["NextContactMetadata"]
            )
        )
    return out
