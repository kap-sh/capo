"""Generated from Smithy shape ``com.amazonaws.emrcontainers#EntryPointArguments``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.entry_point_argument

EntryPointArguments: TypeAlias = list[
    "capo_emr_containers.types.entry_point_argument.EntryPointArgument"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EntryPointArguments) -> list:
    return list(value)


def _deserialize_json(data: list) -> EntryPointArguments:
    return [item for item in data if item is not None]


def _redact_sensitive(value: EntryPointArguments) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
