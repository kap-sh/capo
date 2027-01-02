"""Generated from Smithy shape ``com.amazonaws.macie2#ListJobsFilterCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_list_jobs_filter_term


class ListJobsFilterCriteria(TypedDict, closed=True):
    excludes: NotRequired[
        "capo_macie2.types.__list_of_list_jobs_filter_term.__listOfListJobsFilterTerm"
    ]
    """<p>An array of objects, one for each condition that determines which jobs to exclude from the results.</p>"""
    includes: NotRequired[
        "capo_macie2.types.__list_of_list_jobs_filter_term.__listOfListJobsFilterTerm"
    ]
    """<p>An array of objects, one for each condition that determines which jobs to include in the results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListJobsFilterCriteria) -> dict:
    out: dict = {}
    if "excludes" in value:
        import capo_macie2.types.__list_of_list_jobs_filter_term

        out["excludes"] = (
            capo_macie2.types.__list_of_list_jobs_filter_term._serialize_json(
                value["excludes"]
            )
        )
    if "includes" in value:
        import capo_macie2.types.__list_of_list_jobs_filter_term

        out["includes"] = (
            capo_macie2.types.__list_of_list_jobs_filter_term._serialize_json(
                value["includes"]
            )
        )
    return out
