"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateTemplateAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.template_alias


class CreateTemplateAliasResponse(TypedDict, closed=True):
    template_alias: NotRequired["capo_quicksight.types.template_alias.TemplateAlias"]
    """<p>Information about the template alias.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTemplateAliasResponse:
    out: CreateTemplateAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplateAlias") is not None:
        import capo_quicksight.types.template_alias

        out["template_alias"] = capo_quicksight.types.template_alias._deserialize_json(
            data["TemplateAlias"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
