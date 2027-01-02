"""Generated from Smithy shape ``com.amazonaws.omics#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.arn_list
    import capo_omics.types.status_list
    import capo_omics.types.type_list


class Filter(TypedDict, closed=True):
    resource_arns: NotRequired["capo_omics.types.arn_list.ArnList"]
    """<p>Filter based on the Amazon Resource Number (ARN) of the resource. You can specify up to 10 values.</p>"""
    status: NotRequired["capo_omics.types.status_list.StatusList"]
    """<p>Filter based on the resource status. You can specify up to 10 values.</p>"""
    type: NotRequired["capo_omics.types.type_list.TypeList"]
    """<p>The type of resources to be filtered. You can specify one or more of the resource types.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    if "resource_arns" in value:
        import capo_omics.types.arn_list

        out["resourceArns"] = capo_omics.types.arn_list._serialize_json(
            value["resource_arns"]
        )
    if "status" in value:
        import capo_omics.types.status_list

        out["status"] = capo_omics.types.status_list._serialize_json(value["status"])
    if "type" in value:
        import capo_omics.types.type_list

        out["type"] = capo_omics.types.type_list._serialize_json(value["type"])
    return out
