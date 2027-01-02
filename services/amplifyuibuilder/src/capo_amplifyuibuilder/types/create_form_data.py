"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateFormData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.fields_map
    import capo_amplifyuibuilder.types.form_action_type
    import capo_amplifyuibuilder.types.form_cta
    import capo_amplifyuibuilder.types.form_data_type_config
    import capo_amplifyuibuilder.types.form_name
    import capo_amplifyuibuilder.types.form_style
    import capo_amplifyuibuilder.types.label_decorator
    import capo_amplifyuibuilder.types.sectional_element_map
    import capo_amplifyuibuilder.types.tags


class CreateFormData(TypedDict, closed=True):
    name: "capo_amplifyuibuilder.types.form_name.FormName"
    """<p>The name of the form.</p>"""
    data_type: "capo_amplifyuibuilder.types.form_data_type_config.FormDataTypeConfig"
    """<p>The type of data source to use to create the form.</p>"""
    form_action_type: "capo_amplifyuibuilder.types.form_action_type.FormActionType"
    """<p>Specifies whether to perform a create or update action on the form.</p>"""
    fields: "capo_amplifyuibuilder.types.fields_map.FieldsMap"
    """<p>The configuration information for the form's fields.</p>"""
    style: "capo_amplifyuibuilder.types.form_style.FormStyle"
    """<p>The configuration for the form's style.</p>"""
    sectional_elements: (
        "capo_amplifyuibuilder.types.sectional_element_map.SectionalElementMap"
    )
    """<p>The configuration information for the visual helper elements for the form. These elements are not associated with any data.</p>"""
    schema_version: "str"
    """<p>The schema version of the form.</p>"""
    cta: NotRequired["capo_amplifyuibuilder.types.form_cta.FormCTA"]
    """<p>The <code>FormCTA</code> object that stores the call to action configuration for the form.</p>"""
    tags: NotRequired["capo_amplifyuibuilder.types.tags.Tags"]
    """<p>One or more key-value pairs to use when tagging the form data.</p>"""
    label_decorator: NotRequired[
        "capo_amplifyuibuilder.types.label_decorator.LabelDecorator"
    ]
    """<p>Specifies an icon or decoration to display on the form.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateFormData) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_amplifyuibuilder.types.form_data_type_config

    out["dataType"] = capo_amplifyuibuilder.types.form_data_type_config._serialize_json(
        value["data_type"]
    )
    import capo_amplifyuibuilder.types.form_action_type

    out["formActionType"] = (
        capo_amplifyuibuilder.types.form_action_type._serialize_json(
            value["form_action_type"]
        )
    )
    import capo_amplifyuibuilder.types.fields_map

    out["fields"] = capo_amplifyuibuilder.types.fields_map._serialize_json(
        value["fields"]
    )
    import capo_amplifyuibuilder.types.form_style

    out["style"] = capo_amplifyuibuilder.types.form_style._serialize_json(
        value["style"]
    )
    import capo_amplifyuibuilder.types.sectional_element_map

    out["sectionalElements"] = (
        capo_amplifyuibuilder.types.sectional_element_map._serialize_json(
            value["sectional_elements"]
        )
    )
    out["schemaVersion"] = value["schema_version"]
    if "cta" in value:
        import capo_amplifyuibuilder.types.form_cta

        out["cta"] = capo_amplifyuibuilder.types.form_cta._serialize_json(value["cta"])
    if "tags" in value:
        import capo_amplifyuibuilder.types.tags

        out["tags"] = capo_amplifyuibuilder.types.tags._serialize_json(value["tags"])
    if "label_decorator" in value:
        out["labelDecorator"] = value["label_decorator"]
    return out
