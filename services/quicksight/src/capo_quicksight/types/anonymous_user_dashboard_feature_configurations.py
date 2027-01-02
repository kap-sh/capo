"""Generated from Smithy shape ``com.amazonaws.quicksight#AnonymousUserDashboardFeatureConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.shared_view_configurations


class AnonymousUserDashboardFeatureConfigurations(TypedDict, closed=True):
    shared_view: NotRequired[
        "capo_quicksight.types.shared_view_configurations.SharedViewConfigurations"
    ]
    """<p>The shared view settings of an embedded dashboard.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnonymousUserDashboardFeatureConfigurations) -> dict:
    out: dict = {}
    if "shared_view" in value:
        import capo_quicksight.types.shared_view_configurations

        out["SharedView"] = (
            capo_quicksight.types.shared_view_configurations._serialize_json(
                value["shared_view"]
            )
        )
    return out
