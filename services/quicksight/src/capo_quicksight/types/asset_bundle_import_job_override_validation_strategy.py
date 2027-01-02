"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobOverrideValidationStrategy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class AssetBundleImportJobOverrideValidationStrategy(TypedDict, closed=True):
    strict_mode_for_all_resources: "capo_quicksight.types.boolean.Boolean"
    """<p>A Boolean value that indicates whether to import all analyses and dashboards under strict or lenient mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobOverrideValidationStrategy) -> dict:
    out: dict = {}
    out["StrictModeForAllResources"] = value.get("strict_mode_for_all_resources", False)
    return out


def _deserialize_json(data: dict) -> AssetBundleImportJobOverrideValidationStrategy:
    out: AssetBundleImportJobOverrideValidationStrategy = {}  # type: ignore[typeddict-item]
    if data.get("StrictModeForAllResources") is not None:
        out["strict_mode_for_all_resources"] = data["StrictModeForAllResources"]
    else:
        out["strict_mode_for_all_resources"] = False
    return out
