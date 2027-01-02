"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateSourceTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn


class TemplateSourceTemplate(TypedDict, closed=True):
    arn: "capo_quicksight.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateSourceTemplate) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    return out
