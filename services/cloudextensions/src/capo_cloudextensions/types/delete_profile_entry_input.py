"""Generated from Smithy shape ``com.amazonaws.cloudextensions#DeleteProfileEntryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.identifier


class DeleteProfileEntryInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier of the profile entry."""
    profile_identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier of the owning profile."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProfileEntryInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProfileEntryInput:
    out: DeleteProfileEntryInput = {}  # type: ignore[typeddict-item]
    return out
