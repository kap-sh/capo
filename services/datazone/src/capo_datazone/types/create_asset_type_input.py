"""Generated from Smithy shape ``com.amazonaws.datazone#CreateAssetTypeInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.forms_input_map
    import capo_datazone.types.project_id
    import capo_datazone.types.type_name


class CreateAssetTypeInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The unique identifier of the Amazon DataZone domain where the custom asset type is being created.</p>"""
    name: "capo_datazone.types.type_name.TypeName"
    """<p>The name of the custom asset type.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The descripton of the custom asset type.</p>"""
    forms_input: "capo_datazone.types.forms_input_map.FormsInputMap"
    """<p>The metadata forms that are to be attached to the custom asset type.</p>"""
    owning_project_identifier: "capo_datazone.types.project_id.ProjectId"
    """<p>The identifier of the Amazon DataZone project that is to own the custom asset type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAssetTypeInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_datazone.types.forms_input_map

    out["formsInput"] = capo_datazone.types.forms_input_map._serialize_json(
        value["forms_input"]
    )
    out["owningProjectIdentifier"] = value["owning_project_identifier"]
    return out


def _redact_sensitive(value: CreateAssetTypeInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
