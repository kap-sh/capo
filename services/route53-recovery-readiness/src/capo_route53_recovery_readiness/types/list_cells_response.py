"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ListCellsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_cell_output
    import capo_route53_recovery_readiness.types.__string


class ListCellsResponse(TypedDict, closed=True):
    cells: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_cell_output.__listOfCellOutput"
    ]
    """<p>A list of cells.</p>"""
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCellsResponse:
    out: ListCellsResponse = {}  # type: ignore[typeddict-item]
    if data.get("cells") is not None:
        import capo_route53_recovery_readiness.types.__list_of_cell_output

        out["cells"] = (
            capo_route53_recovery_readiness.types.__list_of_cell_output._deserialize_json(
                data["cells"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
