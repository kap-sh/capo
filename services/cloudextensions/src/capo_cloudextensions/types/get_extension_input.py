"""Generated from Smithy shape ``com.amazonaws.cloudextensions#GetExtensionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.semantic_version


class GetExtensionInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.extension_id.ExtensionId"
    """The id of the extension, such as aws:secretsmanager."""
    extension_version: NotRequired[
        "capo_cloudextensions.types.semantic_version.SemanticVersion"
    ]
    """The version to retrieve. Omit it to retrieve the latest release."""


# --- restJson1 ser/de ---
def serialize_json(value: GetExtensionInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetExtensionInput:
    out: GetExtensionInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("extensionVersion") is not None:
        out["extension_version"] = data["extensionVersion"]
    return out
