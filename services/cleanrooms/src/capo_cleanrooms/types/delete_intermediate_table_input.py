"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DeleteIntermediateTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.intermediate_table_identifier
    import capo_cleanrooms.types.membership_identifier


class DeleteIntermediateTableInput(TypedDict, closed=True):
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>The unique identifier of the membership that contains the intermediate table.</p>"""
    intermediate_table_identifier: "capo_cleanrooms.types.intermediate_table_identifier.IntermediateTableIdentifier"
    """<p>The unique identifier of the intermediate table to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIntermediateTableInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteIntermediateTableInput:
    out: DeleteIntermediateTableInput = {}  # type: ignore[typeddict-item]
    if data.get("membershipIdentifier") is not None:
        out["membership_identifier"] = data["membershipIdentifier"]
    else:
        out["membership_identifier"] = ""
    if data.get("intermediateTableIdentifier") is not None:
        out["intermediate_table_identifier"] = data["intermediateTableIdentifier"]
    else:
        out["intermediate_table_identifier"] = ""
    return out
