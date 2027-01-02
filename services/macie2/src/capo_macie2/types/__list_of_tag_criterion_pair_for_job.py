"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfTagCriterionPairForJob``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.tag_criterion_pair_for_job

__listOfTagCriterionPairForJob: TypeAlias = list[
    "capo_macie2.types.tag_criterion_pair_for_job.TagCriterionPairForJob"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfTagCriterionPairForJob) -> list:
    import capo_macie2.types.tag_criterion_pair_for_job

    out: list = []
    for item in value:
        out.append(capo_macie2.types.tag_criterion_pair_for_job._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfTagCriterionPairForJob:
    import capo_macie2.types.tag_criterion_pair_for_job

    out: __listOfTagCriterionPairForJob = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.tag_criterion_pair_for_job._deserialize_json(item))
    return out
