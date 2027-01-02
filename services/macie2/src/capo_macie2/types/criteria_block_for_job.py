"""Generated from Smithy shape ``com.amazonaws.macie2#CriteriaBlockForJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_criteria_for_job

CriteriaBlockForJob = TypedDict(
    "CriteriaBlockForJob",
    {
        "and": NotRequired[
            "capo_macie2.types.__list_of_criteria_for_job.__listOfCriteriaForJob"
        ],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: CriteriaBlockForJob) -> dict:
    out: dict = {}
    if "and" in value:
        import capo_macie2.types.__list_of_criteria_for_job

        out["and"] = capo_macie2.types.__list_of_criteria_for_job._serialize_json(
            value["and"]
        )
    return out


def _deserialize_json(data: dict) -> CriteriaBlockForJob:
    out: CriteriaBlockForJob = {}  # type: ignore[typeddict-item]
    if data.get("and") is not None:
        import capo_macie2.types.__list_of_criteria_for_job

        out["and"] = capo_macie2.types.__list_of_criteria_for_job._deserialize_json(
            data["and"]
        )
    return out
