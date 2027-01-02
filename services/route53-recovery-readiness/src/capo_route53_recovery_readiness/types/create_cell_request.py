"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#CreateCellRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of__string
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.tags


class CreateCellRequest(TypedDict, closed=True):
    cell_name: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The name of the cell to create.</p>"""
    cells: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of__string.__listOf__string"
    ]
    """<p>A list of cell Amazon Resource Names (ARNs) contained within this cell, for use in nested cells. For example, Availability Zones within specific Amazon Web Services Regions.</p>"""
    tags: NotRequired["capo_route53_recovery_readiness.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCellRequest) -> dict:
    out: dict = {}
    if "cell_name" in value:
        out["cellName"] = value["cell_name"]
    if "cells" in value:
        import capo_route53_recovery_readiness.types.__list_of__string

        out["cells"] = (
            capo_route53_recovery_readiness.types.__list_of__string._serialize_json(
                value["cells"]
            )
        )
    if "tags" in value:
        import capo_route53_recovery_readiness.types.tags

        out["tags"] = capo_route53_recovery_readiness.types.tags._serialize_json(
            value["tags"]
        )
    return out
