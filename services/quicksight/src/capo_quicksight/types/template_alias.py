"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateAlias``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.alias_name
    import capo_quicksight.types.arn
    import capo_quicksight.types.version_number


class TemplateAlias(TypedDict, closed=True):
    alias_name: NotRequired["capo_quicksight.types.alias_name.AliasName"]
    """<p>The display name of the template alias.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the template alias.</p>"""
    template_version_number: NotRequired[
        "capo_quicksight.types.version_number.VersionNumber"
    ]
    """<p>The version number of the template alias.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateAlias:
    out: TemplateAlias = {}  # type: ignore[typeddict-item]
    if data.get("AliasName") is not None:
        out["alias_name"] = data["AliasName"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("TemplateVersionNumber") is not None:
        out["template_version_number"] = data["TemplateVersionNumber"]
    return out
