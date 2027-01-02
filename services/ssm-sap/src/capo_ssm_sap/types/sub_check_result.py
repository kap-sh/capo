"""Generated from Smithy shape ``com.amazonaws.ssmsap#SubCheckResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.sub_check_references_list
    import capo_ssm_sap.types.sub_check_result_id


class SubCheckResult(TypedDict, closed=True):
    id: NotRequired["capo_ssm_sap.types.sub_check_result_id.SubCheckResultId"]
    """<p>The unique identifier of the sub-check result.</p>"""
    name: NotRequired["str"]
    """<p>The name of the sub-check.</p>"""
    description: NotRequired["str"]
    """<p>A description of what the sub-check validates.</p>"""
    references: NotRequired[
        "capo_ssm_sap.types.sub_check_references_list.SubCheckReferencesList"
    ]
    """<p>A list of references or documentation links related to the sub-check.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubCheckResult:
    out: SubCheckResult = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("References") is not None:
        import capo_ssm_sap.types.sub_check_references_list

        out["references"] = (
            capo_ssm_sap.types.sub_check_references_list._deserialize_json(
                data["References"]
            )
        )
    return out
