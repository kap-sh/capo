"""Generated from Smithy shape ``com.amazonaws.cloudextensions#VersionPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.semantic_version_selector
    import capo_cloudextensions.types.update_strategy


class VersionPolicy(TypedDict, closed=True):
    update_strategy: NotRequired[
        "capo_cloudextensions.types.update_strategy.UpdateStrategy"
    ]
    """The update strategy to use when a new extension version is available."""
    version_selector: NotRequired[
        "capo_cloudextensions.types.semantic_version_selector.SemanticVersionSelector"
    ]
    """An optional version selector that constrains which versions are eligible. If the strategy is AUTOMATIC, this allows limiting updates to patches within a minor version. When MANUAL, the value must correspond to a specific Extension version"""


# --- restJson1 ser/de ---
def _serialize_json(value: VersionPolicy) -> dict:
    out: dict = {}
    if "update_strategy" in value:
        import capo_cloudextensions.types.update_strategy

        out["updateStrategy"] = (
            capo_cloudextensions.types.update_strategy._serialize_json(
                value["update_strategy"]
            )
        )
    if "version_selector" in value:
        out["versionSelector"] = value["version_selector"]
    return out


def _deserialize_json(data: dict) -> VersionPolicy:
    out: VersionPolicy = {}  # type: ignore[typeddict-item]
    if data.get("updateStrategy") is not None:
        import capo_cloudextensions.types.update_strategy

        out["update_strategy"] = (
            capo_cloudextensions.types.update_strategy._deserialize_json(
                data["updateStrategy"]
            )
        )
    if data.get("versionSelector") is not None:
        out["version_selector"] = data["versionSelector"]
    return out
