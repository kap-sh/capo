"""Generated from Smithy shape ``com.amazonaws.macie2#CriteriaForJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.simple_criterion_for_job
    import capo_macie2.types.tag_criterion_for_job


class CriteriaForJob(TypedDict, closed=True):
    simple_criterion: NotRequired[
        "capo_macie2.types.simple_criterion_for_job.SimpleCriterionForJob"
    ]
    """<p>A property-based condition that defines a property, operator, and one or more values for including or excluding buckets from the job.</p>"""
    tag_criterion: NotRequired[
        "capo_macie2.types.tag_criterion_for_job.TagCriterionForJob"
    ]
    """<p>A tag-based condition that defines an operator and tag keys, tag values, or tag key and value pairs for including or excluding buckets from the job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CriteriaForJob) -> dict:
    out: dict = {}
    if "simple_criterion" in value:
        import capo_macie2.types.simple_criterion_for_job

        out["simpleCriterion"] = (
            capo_macie2.types.simple_criterion_for_job._serialize_json(
                value["simple_criterion"]
            )
        )
    if "tag_criterion" in value:
        import capo_macie2.types.tag_criterion_for_job

        out["tagCriterion"] = capo_macie2.types.tag_criterion_for_job._serialize_json(
            value["tag_criterion"]
        )
    return out


def _deserialize_json(data: dict) -> CriteriaForJob:
    out: CriteriaForJob = {}  # type: ignore[typeddict-item]
    if data.get("simpleCriterion") is not None:
        import capo_macie2.types.simple_criterion_for_job

        out["simple_criterion"] = (
            capo_macie2.types.simple_criterion_for_job._deserialize_json(
                data["simpleCriterion"]
            )
        )
    if data.get("tagCriterion") is not None:
        import capo_macie2.types.tag_criterion_for_job

        out["tag_criterion"] = (
            capo_macie2.types.tag_criterion_for_job._deserialize_json(
                data["tagCriterion"]
            )
        )
    return out
