"""Generated from Smithy shape ``com.amazonaws.macie2#ListSensitivityInspectionTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_sensitivity_inspection_templates_entry
    import capo_macie2.types.__string


class ListSensitivityInspectionTemplatesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""
    sensitivity_inspection_templates: NotRequired[
        "capo_macie2.types.__list_of_sensitivity_inspection_templates_entry.__listOfSensitivityInspectionTemplatesEntry"
    ]
    """<p>An array that specifies the unique identifier and name of the sensitivity inspection template for the account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSensitivityInspectionTemplatesResponse:
    out: ListSensitivityInspectionTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("sensitivityInspectionTemplates") is not None:
        import capo_macie2.types.__list_of_sensitivity_inspection_templates_entry

        out["sensitivity_inspection_templates"] = (
            capo_macie2.types.__list_of_sensitivity_inspection_templates_entry._deserialize_json(
                data["sensitivityInspectionTemplates"]
            )
        )
    return out
