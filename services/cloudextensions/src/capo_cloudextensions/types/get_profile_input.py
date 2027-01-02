"""Generated from Smithy shape ``com.amazonaws.cloudextensions#GetProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.identifier


class GetProfileInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier (id or name) of the profile."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProfileInput) -> dict:
    out: dict = {}
    return out
