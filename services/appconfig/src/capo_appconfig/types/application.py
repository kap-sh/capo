"""Generated from Smithy shape ``com.amazonaws.appconfig#Application``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.description
    import capo_appconfig.types.id
    import capo_appconfig.types.name


class Application(TypedDict, closed=True):
    id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The application ID.</p>"""
    name: NotRequired["capo_appconfig.types.name.Name"]
    """<p>The application name.</p>"""
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>The description of the application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Application:
    out: Application = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
