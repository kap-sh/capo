"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetConfiguredTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_identifier


class GetConfiguredTableInput(TypedDict, closed=True):
    configured_table_identifier: (
        "capo_cleanrooms.types.configured_table_identifier.ConfiguredTableIdentifier"
    )
    """<p>The unique ID for the configured table to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetConfiguredTableInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetConfiguredTableInput:
    out: GetConfiguredTableInput = {}  # type: ignore[typeddict-item]
    if data.get("configuredTableIdentifier") is not None:
        out["configured_table_identifier"] = data["configuredTableIdentifier"]
    else:
        out["configured_table_identifier"] = ""
    return out
