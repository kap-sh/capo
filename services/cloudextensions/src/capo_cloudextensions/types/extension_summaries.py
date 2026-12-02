"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ExtensionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.extension_summary

ExtensionSummaries: TypeAlias = list[
    "capo_cloudextensions.types.extension_summary.ExtensionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ExtensionSummaries) -> list:
    import capo_cloudextensions.types.extension_summary

    out: list = []
    for item in value:
        out.append(capo_cloudextensions.types.extension_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ExtensionSummaries:
    import capo_cloudextensions.types.extension_summary

    out: ExtensionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudextensions.types.extension_summary.deserialize_json(item))
    return out
