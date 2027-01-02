"""Generated from Smithy shape ``com.amazonaws.qapps#CreateQAppInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.app_definition_input
    import capo_qapps.types.description
    import capo_qapps.types.instance_id
    import capo_qapps.types.tag_map
    import capo_qapps.types.title


class CreateQAppInput(TypedDict, closed=True):
    instance_id: "capo_qapps.types.instance_id.InstanceId"
    """<p>The unique identifier of the Amazon Q Business application environment instance.</p>"""
    title: "capo_qapps.types.title.Title"
    """<p>The title of the new Q App.</p>"""
    description: NotRequired["capo_qapps.types.description.Description"]
    """<p>The description of the new Q App.</p>"""
    app_definition: "capo_qapps.types.app_definition_input.AppDefinitionInput"
    """<p>The definition of the new Q App, specifying the cards and flow.</p>"""
    tags: NotRequired["capo_qapps.types.tag_map.TagMap"]
    """<p>Optional tags to associate with the new Q App.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateQAppInput) -> dict:
    out: dict = {}
    out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_qapps.types.app_definition_input

    out["appDefinition"] = capo_qapps.types.app_definition_input._serialize_json(
        value["app_definition"]
    )
    if "tags" in value:
        import capo_qapps.types.tag_map

        out["tags"] = capo_qapps.types.tag_map._serialize_json(value["tags"])
    return out
