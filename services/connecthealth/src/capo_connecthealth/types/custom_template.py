"""Generated from Smithy shape ``com.amazonaws.connecthealth#CustomTemplate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.base_section_selection
    import capo_connecthealth.types.custom_template_base
    import capo_connecthealth.types.template_instructions


class CustomTemplate(TypedDict, closed=True):
    template_type: "capo_connecthealth.types.custom_template_base.CustomTemplateBase"
    """<p>The base template type to customize</p>"""
    template_instructions: (
        "capo_connecthealth.types.template_instructions.TemplateInstructions"
    )
    """<p>Custom instructions for each section of the template. If you provide instructions, specify 1 to 20. If you omit them, you must set <code>baseSectionsToInclude</code>, and the note contains only the standard sections that you keep.</p> <p>Without <code>baseSectionsToInclude</code>, the note contains exactly the sections that these instructions define.</p> <p>With <code>baseSectionsToInclude</code>, an instruction whose <code>sectionHeader</code> is the name of a standard section that you keep rewrites that section. An instruction with any other header adds a section to the note. The service rejects a header that names a standard section that you don't keep. It also rejects a header that matches a standard section name except for case or underscores, for example <code>plan</code> or <code>HistoryOfPresentIllness</code>. Section headers must be unique.</p>"""
    base_sections_to_include: NotRequired[
        "capo_connecthealth.types.base_section_selection.BaseSectionSelection"
    ]
    """<p>Additive template customization is in preview release for Amazon Connect Health and is subject to change. To request access to this feature, contact your AWS account team.</p> <p>The standard sections of the base template (<code>templateType</code>) to keep in the note. The service generates the sections that you keep as it does for the base template, so you only need to provide instructions for the sections that you add or rewrite. You can use this only when <code>templateType</code> is <code>HISTORY_AND_PHYSICAL</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CustomTemplate) -> dict:
    out: dict = {}
    import capo_connecthealth.types.custom_template_base

    out["templateType"] = capo_connecthealth.types.custom_template_base.serialize_json(
        value["template_type"]
    )
    import capo_connecthealth.types.template_instructions

    out["templateInstructions"] = (
        capo_connecthealth.types.template_instructions.serialize_json(
            value.get("template_instructions", [])
        )
    )
    if "base_sections_to_include" in value:
        import capo_connecthealth.types.base_section_selection

        out["baseSectionsToInclude"] = (
            capo_connecthealth.types.base_section_selection.serialize_json(
                value["base_sections_to_include"]
            )
        )
    return out


def deserialize_json(data: dict) -> CustomTemplate:
    out: CustomTemplate = {}  # type: ignore[typeddict-item]
    if data.get("templateType") is not None:
        import capo_connecthealth.types.custom_template_base

        out["template_type"] = (
            capo_connecthealth.types.custom_template_base.deserialize_json(
                data["templateType"]
            )
        )
    else:
        import typing

        out["template_type"] = typing.cast(
            "capo_connecthealth.types.custom_template_base.CustomTemplateBase", ""
        )
    if data.get("templateInstructions") is not None:
        import capo_connecthealth.types.template_instructions

        out["template_instructions"] = (
            capo_connecthealth.types.template_instructions.deserialize_json(
                data["templateInstructions"]
            )
        )
    else:
        out["template_instructions"] = []
    if data.get("baseSectionsToInclude") is not None:
        import capo_connecthealth.types.base_section_selection

        out["base_sections_to_include"] = (
            capo_connecthealth.types.base_section_selection.deserialize_json(
                data["baseSectionsToInclude"]
            )
        )
    return out


def redact_sensitive(value: CustomTemplate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "template_instructions" in value:
        import capo_connecthealth.types.template_instructions

        out["template_instructions"] = (
            capo_connecthealth.types.template_instructions.redact_sensitive(
                value["template_instructions"]
            )
        )
    return out
