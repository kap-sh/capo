"""Generated from Smithy shape ``com.amazonaws.cloudextensions#DeleteProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.identifier


class DeleteProfileInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier (id or name) of the profile to delete."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteProfileInput) -> dict:
    out: dict = {}
    return out
