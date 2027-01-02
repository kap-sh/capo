"""Generated from Smithy shape ``com.amazonaws.schemas#GetDiscoveredSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__list_of_get_discovered_schema_version_item_input
    import capo_schemas.types.type


class GetDiscoveredSchemaRequest(TypedDict, closed=True):
    events: NotRequired[
        "capo_schemas.types.__list_of_get_discovered_schema_version_item_input.__listOfGetDiscoveredSchemaVersionItemInput"
    ]
    """<p>An array of strings where each string is a JSON event. These are the events that were used to generate the schema. The array includes a single type of event and has a maximum size of 10 events.</p>"""
    type: NotRequired["capo_schemas.types.type.Type"]
    """<p>The type of event.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDiscoveredSchemaRequest) -> dict:
    out: dict = {}
    if "events" in value:
        import capo_schemas.types.__list_of_get_discovered_schema_version_item_input

        out["Events"] = (
            capo_schemas.types.__list_of_get_discovered_schema_version_item_input._serialize_json(
                value["events"]
            )
        )
    if "type" in value:
        import capo_schemas.types.type

        out["Type"] = capo_schemas.types.type._serialize_json(value["type"])
    return out
