"""Generated from Smithy shape ``com.amazonaws.glue#StatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table
    import capo_glue.types.view_validation_list


class StatusDetails(TypedDict, closed=True):
    requested_change: NotRequired["capo_glue.types.table.Table"]
    """<p>A <code>Table</code> object representing the requested changes.</p>"""
    view_validations: NotRequired[
        "capo_glue.types.view_validation_list.ViewValidationList"
    ]
    """<p>A list of <code>ViewValidation</code> objects that contain information for an analytical engine to validate a view.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StatusDetails:
    out: StatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("RequestedChange") is not None:
        import capo_glue.types.table

        out["requested_change"] = capo_glue.types.table._deserialize_aws_json_1_1(
            data["RequestedChange"]
        )
    if data.get("ViewValidations") is not None:
        import capo_glue.types.view_validation_list

        out["view_validations"] = (
            capo_glue.types.view_validation_list._deserialize_aws_json_1_1(
                data["ViewValidations"]
            )
        )
    return out
