"""Generated from Smithy shape ``com.amazonaws.macie2#TagCriterionForJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_tag_criterion_pair_for_job
    import capo_macie2.types.job_comparator


class TagCriterionForJob(TypedDict, closed=True):
    comparator: NotRequired["capo_macie2.types.job_comparator.JobComparator"]
    """<p>The operator to use in the condition. Valid values are EQ (equals) and NE (not equals).</p>"""
    tag_values: NotRequired[
        "capo_macie2.types.__list_of_tag_criterion_pair_for_job.__listOfTagCriterionPairForJob"
    ]
    """<p>The tag keys, tag values, or tag key and value pairs to use in the condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagCriterionForJob) -> dict:
    out: dict = {}
    if "comparator" in value:
        import capo_macie2.types.job_comparator

        out["comparator"] = capo_macie2.types.job_comparator._serialize_json(
            value["comparator"]
        )
    if "tag_values" in value:
        import capo_macie2.types.__list_of_tag_criterion_pair_for_job

        out["tagValues"] = (
            capo_macie2.types.__list_of_tag_criterion_pair_for_job._serialize_json(
                value["tag_values"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TagCriterionForJob:
    out: TagCriterionForJob = {}  # type: ignore[typeddict-item]
    if data.get("comparator") is not None:
        import capo_macie2.types.job_comparator

        out["comparator"] = capo_macie2.types.job_comparator._deserialize_json(
            data["comparator"]
        )
    if data.get("tagValues") is not None:
        import capo_macie2.types.__list_of_tag_criterion_pair_for_job

        out["tag_values"] = (
            capo_macie2.types.__list_of_tag_criterion_pair_for_job._deserialize_json(
                data["tagValues"]
            )
        )
    return out
