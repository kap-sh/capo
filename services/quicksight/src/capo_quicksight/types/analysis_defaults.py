"""Generated from Smithy shape ``com.amazonaws.quicksight#AnalysisDefaults``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.default_new_sheet_configuration


class AnalysisDefaults(TypedDict, closed=True):
    default_new_sheet_configuration: "capo_quicksight.types.default_new_sheet_configuration.DefaultNewSheetConfiguration"
    """<p>The configuration for default new sheet settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisDefaults) -> dict:
    out: dict = {}
    import capo_quicksight.types.default_new_sheet_configuration

    out["DefaultNewSheetConfiguration"] = (
        capo_quicksight.types.default_new_sheet_configuration._serialize_json(
            value["default_new_sheet_configuration"]
        )
    )
    return out


def _deserialize_json(data: dict) -> AnalysisDefaults:
    out: AnalysisDefaults = {}  # type: ignore[typeddict-item]
    if data.get("DefaultNewSheetConfiguration") is not None:
        import capo_quicksight.types.default_new_sheet_configuration

        out["default_new_sheet_configuration"] = (
            capo_quicksight.types.default_new_sheet_configuration._deserialize_json(
                data["DefaultNewSheetConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "AnalysisDefaults.default_new_sheet_configuration required"
        )
    return out
