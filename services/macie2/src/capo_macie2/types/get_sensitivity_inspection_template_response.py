"""Generated from Smithy shape ``com.amazonaws.macie2#GetSensitivityInspectionTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.sensitivity_inspection_template_excludes
    import capo_macie2.types.sensitivity_inspection_template_id
    import capo_macie2.types.sensitivity_inspection_template_includes


class GetSensitivityInspectionTemplateResponse(TypedDict, closed=True):
    description: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The custom description of the template.</p>"""
    excludes: NotRequired[
        "capo_macie2.types.sensitivity_inspection_template_excludes.SensitivityInspectionTemplateExcludes"
    ]
    """<p>The managed data identifiers that are explicitly excluded (not used) when performing automated sensitive data discovery.</p>"""
    includes: NotRequired[
        "capo_macie2.types.sensitivity_inspection_template_includes.SensitivityInspectionTemplateIncludes"
    ]
    """<p>The allow lists, custom data identifiers, and managed data identifiers that are explicitly included (used) when performing automated sensitive data discovery.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the template: automated-sensitive-data-discovery.</p>"""
    sensitivity_inspection_template_id: NotRequired[
        "capo_macie2.types.sensitivity_inspection_template_id.SensitivityInspectionTemplateId"
    ]
    """<p>The unique identifier for the template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSensitivityInspectionTemplateResponse:
    out: GetSensitivityInspectionTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("excludes") is not None:
        import capo_macie2.types.sensitivity_inspection_template_excludes

        out["excludes"] = (
            capo_macie2.types.sensitivity_inspection_template_excludes._deserialize_json(
                data["excludes"]
            )
        )
    if data.get("includes") is not None:
        import capo_macie2.types.sensitivity_inspection_template_includes

        out["includes"] = (
            capo_macie2.types.sensitivity_inspection_template_includes._deserialize_json(
                data["includes"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("sensitivityInspectionTemplateId") is not None:
        out["sensitivity_inspection_template_id"] = data[
            "sensitivityInspectionTemplateId"
        ]
    return out
