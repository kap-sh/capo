"""Generated from Smithy shape ``com.amazonaws.cloudextensions#GetProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.identifier


class GetProfileInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier (id or name) of the profile."""


# --- restJson1 ser/de ---
def serialize_json(value: GetProfileInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProfileInput:
    out: GetProfileInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
