"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#Specialization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.case_study_id_list
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.specialization_id
    import capo_marketplace_discovery.types.specialization_type_list


class Specialization(TypedDict, closed=True):
    specialization_id: (
        "capo_marketplace_discovery.types.specialization_id.SpecializationId"
    )
    """<p>The unique identifier of the specialization.</p>"""
    specialization_name: (
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    )
    """<p>The name of the specialization displayed to you.</p>"""
    description: NotRequired[
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    ]
    """<p>A description of the specialization displayed to you.</p>"""
    specialization_types: "capo_marketplace_discovery.types.specialization_type_list.SpecializationTypeList"
    """<p>The types that categorize this specialization.</p>"""
    case_study_ids: NotRequired[
        "capo_marketplace_discovery.types.case_study_id_list.CaseStudyIdList"
    ]
    """<p>The identifiers of the case studies that this specialization cites. Retrieve the case studies with the <code>CASE_STUDY</code> attribute type.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Specialization) -> dict:
    out: dict = {}
    out["specializationId"] = value["specialization_id"]
    out["specializationName"] = value["specialization_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_marketplace_discovery.types.specialization_type_list

    out["specializationTypes"] = (
        capo_marketplace_discovery.types.specialization_type_list.serialize_json(
            value["specialization_types"]
        )
    )
    if "case_study_ids" in value:
        import capo_marketplace_discovery.types.case_study_id_list

        out["caseStudyIds"] = (
            capo_marketplace_discovery.types.case_study_id_list.serialize_json(
                value["case_study_ids"]
            )
        )
    return out


def deserialize_json(data: dict) -> Specialization:
    out: Specialization = {}  # type: ignore[typeddict-item]
    if data.get("specializationId") is not None:
        out["specialization_id"] = data["specializationId"]
    else:
        out["specialization_id"] = ""
    if data.get("specializationName") is not None:
        out["specialization_name"] = data["specializationName"]
    else:
        out["specialization_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("specializationTypes") is not None:
        import capo_marketplace_discovery.types.specialization_type_list

        out["specialization_types"] = (
            capo_marketplace_discovery.types.specialization_type_list.deserialize_json(
                data["specializationTypes"]
            )
        )
    else:
        out["specialization_types"] = []
    if data.get("caseStudyIds") is not None:
        import capo_marketplace_discovery.types.case_study_id_list

        out["case_study_ids"] = (
            capo_marketplace_discovery.types.case_study_id_list.deserialize_json(
                data["caseStudyIds"]
            )
        )
    return out
