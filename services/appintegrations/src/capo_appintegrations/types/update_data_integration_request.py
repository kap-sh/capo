"""Generated from Smithy shape ``com.amazonaws.appintegrations#UpdateDataIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.description
    import capo_appintegrations.types.identifier
    import capo_appintegrations.types.name


class UpdateDataIntegrationRequest(TypedDict, closed=True):
    identifier: "capo_appintegrations.types.identifier.Identifier"
    """<p>A unique identifier for the DataIntegration.</p>"""
    name: NotRequired["capo_appintegrations.types.name.Name"]
    """<p>The name of the DataIntegration.</p>"""
    description: NotRequired["capo_appintegrations.types.description.Description"]
    """<p>A description of the DataIntegration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateDataIntegrationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    return out


def deserialize_json(data: dict) -> UpdateDataIntegrationRequest:
    out: UpdateDataIntegrationRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
