"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOfApplicationSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.application_summary

__listOfApplicationSummary: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfApplicationSummary:
    import capo_serverlessapplicationrepository.types.application_summary

    out: __listOfApplicationSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_serverlessapplicationrepository.types.application_summary._deserialize_json(
                item
            )
        )
    return out
