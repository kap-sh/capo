"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardSourceEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_source_template


class DashboardSourceEntity(TypedDict, closed=True):
    source_template: NotRequired[
        "capo_quicksight.types.dashboard_source_template.DashboardSourceTemplate"
    ]
    """<p>Source template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DashboardSourceEntity) -> dict:
    out: dict = {}
    if "source_template" in value:
        import capo_quicksight.types.dashboard_source_template

        out["SourceTemplate"] = (
            capo_quicksight.types.dashboard_source_template._serialize_json(
                value["source_template"]
            )
        )
    return out
