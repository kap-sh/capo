"""Generated from Smithy shape ``com.amazonaws.datazone#EnvironmentBlueprintSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.environment_blueprint_summary

EnvironmentBlueprintSummaries: TypeAlias = list[
    "capo_datazone.types.environment_blueprint_summary.EnvironmentBlueprintSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentBlueprintSummaries:
    import capo_datazone.types.environment_blueprint_summary

    out: EnvironmentBlueprintSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.environment_blueprint_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: EnvironmentBlueprintSummaries) -> list[Any]:
    import capo_datazone.types.environment_blueprint_summary

    return [
        capo_datazone.types.environment_blueprint_summary._redact_sensitive(item)
        for item in value
    ]
