"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOfApplicationDependencySummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.application_dependency_summary

__listOfApplicationDependencySummary: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.application_dependency_summary.ApplicationDependencySummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfApplicationDependencySummary:
    import capo_serverlessapplicationrepository.types.application_dependency_summary

    out: __listOfApplicationDependencySummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_serverlessapplicationrepository.types.application_dependency_summary.deserialize_json(
                item
            )
        )
    return out
