"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeThemeAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.theme_alias


class DescribeThemeAliasResponse(TypedDict, closed=True):
    theme_alias: NotRequired["capo_quicksight.types.theme_alias.ThemeAlias"]
    """<p>Information about the theme alias.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeThemeAliasResponse:
    out: DescribeThemeAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("ThemeAlias") is not None:
        import capo_quicksight.types.theme_alias

        out["theme_alias"] = capo_quicksight.types.theme_alias._deserialize_json(
            data["ThemeAlias"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
