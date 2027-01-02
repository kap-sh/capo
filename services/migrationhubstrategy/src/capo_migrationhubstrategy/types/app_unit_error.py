"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AppUnitError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.app_unit_error_category


class AppUnitError(TypedDict, closed=True):
    app_unit_error_category: NotRequired[
        "capo_migrationhubstrategy.types.app_unit_error_category.AppUnitErrorCategory"
    ]
    """<p>The category of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppUnitError:
    out: AppUnitError = {}  # type: ignore[typeddict-item]
    if data.get("appUnitErrorCategory") is not None:
        out["app_unit_error_category"] = data["appUnitErrorCategory"]
    return out
