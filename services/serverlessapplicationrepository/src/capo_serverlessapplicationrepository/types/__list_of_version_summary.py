"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOfVersionSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.version_summary

__listOfVersionSummary: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.version_summary.VersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfVersionSummary:
    import capo_serverlessapplicationrepository.types.version_summary

    out: __listOfVersionSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_serverlessapplicationrepository.types.version_summary._deserialize_json(
                item
            )
        )
    return out
