"""Generated from Smithy shape ``com.amazonaws.applicationsignals#CompositeSliComponents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.composite_sli_component

CompositeSliComponents: TypeAlias = list[
    "capo_application_signals.types.composite_sli_component.CompositeSliComponent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CompositeSliComponents) -> list:
    import capo_application_signals.types.composite_sli_component

    out: list = []
    for item in value:
        out.append(
            capo_application_signals.types.composite_sli_component._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CompositeSliComponents:
    import capo_application_signals.types.composite_sli_component

    out: CompositeSliComponents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.composite_sli_component._deserialize_json(
                item
            )
        )
    return out
