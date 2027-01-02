"""Generated from Smithy shape ``com.amazonaws.quicksight#ContextualAccentPalette``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.palette


class ContextualAccentPalette(TypedDict, closed=True):
    connection: NotRequired["capo_quicksight.types.palette.Palette"]
    visualization: NotRequired["capo_quicksight.types.palette.Palette"]
    insight: NotRequired["capo_quicksight.types.palette.Palette"]
    automation: NotRequired["capo_quicksight.types.palette.Palette"]


# --- restJson1 ser/de ---
def _serialize_json(value: ContextualAccentPalette) -> dict:
    out: dict = {}
    if "connection" in value:
        import capo_quicksight.types.palette

        out["Connection"] = capo_quicksight.types.palette._serialize_json(
            value["connection"]
        )
    if "visualization" in value:
        import capo_quicksight.types.palette

        out["Visualization"] = capo_quicksight.types.palette._serialize_json(
            value["visualization"]
        )
    if "insight" in value:
        import capo_quicksight.types.palette

        out["Insight"] = capo_quicksight.types.palette._serialize_json(value["insight"])
    if "automation" in value:
        import capo_quicksight.types.palette

        out["Automation"] = capo_quicksight.types.palette._serialize_json(
            value["automation"]
        )
    return out


def _deserialize_json(data: dict) -> ContextualAccentPalette:
    out: ContextualAccentPalette = {}  # type: ignore[typeddict-item]
    if data.get("Connection") is not None:
        import capo_quicksight.types.palette

        out["connection"] = capo_quicksight.types.palette._deserialize_json(
            data["Connection"]
        )
    if data.get("Visualization") is not None:
        import capo_quicksight.types.palette

        out["visualization"] = capo_quicksight.types.palette._deserialize_json(
            data["Visualization"]
        )
    if data.get("Insight") is not None:
        import capo_quicksight.types.palette

        out["insight"] = capo_quicksight.types.palette._deserialize_json(
            data["Insight"]
        )
    if data.get("Automation") is not None:
        import capo_quicksight.types.palette

        out["automation"] = capo_quicksight.types.palette._deserialize_json(
            data["Automation"]
        )
    return out
