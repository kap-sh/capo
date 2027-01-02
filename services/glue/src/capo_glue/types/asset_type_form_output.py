"""Generated from Smithy shape ``com.amazonaws.glue#AssetTypeFormOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.form_type_id


class AssetTypeFormOutput(TypedDict, closed=True):
    form_type_id: NotRequired["capo_glue.types.form_type_id.FormTypeId"]
    """<p>The identifier of the form type that defines the form's schema.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssetTypeFormOutput:
    out: AssetTypeFormOutput = {}  # type: ignore[typeddict-item]
    if data.get("FormTypeId") is not None:
        out["form_type_id"] = data["FormTypeId"]
    return out
