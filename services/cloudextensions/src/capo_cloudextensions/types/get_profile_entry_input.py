"""Generated from Smithy shape ``com.amazonaws.cloudextensions#GetProfileEntryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.identifier


class GetProfileEntryInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier (id or name) of the profile entry."""
    profile_identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier of the owning profile."""


# --- restJson1 ser/de ---
def serialize_json(value: GetProfileEntryInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProfileEntryInput:
    out: GetProfileEntryInput = {}  # type: ignore[typeddict-item]
    return out
