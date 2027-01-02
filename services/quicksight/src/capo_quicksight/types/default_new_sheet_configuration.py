"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultNewSheetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.default_interactive_layout_configuration
    import capo_quicksight.types.default_paginated_layout_configuration
    import capo_quicksight.types.sheet_content_type


class DefaultNewSheetConfiguration(TypedDict, closed=True):
    interactive_layout_configuration: NotRequired[
        "capo_quicksight.types.default_interactive_layout_configuration.DefaultInteractiveLayoutConfiguration"
    ]
    """<p>The options that determine the default settings for interactive layout configuration.</p>"""
    paginated_layout_configuration: NotRequired[
        "capo_quicksight.types.default_paginated_layout_configuration.DefaultPaginatedLayoutConfiguration"
    ]
    """<p>The options that determine the default settings for a paginated layout configuration.</p>"""
    sheet_content_type: NotRequired[
        "capo_quicksight.types.sheet_content_type.SheetContentType"
    ]
    """<p>The option that determines the sheet content type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultNewSheetConfiguration) -> dict:
    out: dict = {}
    if "interactive_layout_configuration" in value:
        import capo_quicksight.types.default_interactive_layout_configuration

        out["InteractiveLayoutConfiguration"] = (
            capo_quicksight.types.default_interactive_layout_configuration._serialize_json(
                value["interactive_layout_configuration"]
            )
        )
    if "paginated_layout_configuration" in value:
        import capo_quicksight.types.default_paginated_layout_configuration

        out["PaginatedLayoutConfiguration"] = (
            capo_quicksight.types.default_paginated_layout_configuration._serialize_json(
                value["paginated_layout_configuration"]
            )
        )
    if "sheet_content_type" in value:
        import capo_quicksight.types.sheet_content_type

        out["SheetContentType"] = (
            capo_quicksight.types.sheet_content_type._serialize_json(
                value["sheet_content_type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultNewSheetConfiguration:
    out: DefaultNewSheetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("InteractiveLayoutConfiguration") is not None:
        import capo_quicksight.types.default_interactive_layout_configuration

        out["interactive_layout_configuration"] = (
            capo_quicksight.types.default_interactive_layout_configuration._deserialize_json(
                data["InteractiveLayoutConfiguration"]
            )
        )
    if data.get("PaginatedLayoutConfiguration") is not None:
        import capo_quicksight.types.default_paginated_layout_configuration

        out["paginated_layout_configuration"] = (
            capo_quicksight.types.default_paginated_layout_configuration._deserialize_json(
                data["PaginatedLayoutConfiguration"]
            )
        )
    if data.get("SheetContentType") is not None:
        import capo_quicksight.types.sheet_content_type

        out["sheet_content_type"] = (
            capo_quicksight.types.sheet_content_type._deserialize_json(
                data["SheetContentType"]
            )
        )
    return out
