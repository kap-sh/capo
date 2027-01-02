"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchAssociateProjectAssetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_associate_project_assets_errors


class BatchAssociateProjectAssetsResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_iotsitewise.types.batch_associate_project_assets_errors.BatchAssociateProjectAssetsErrors"
    ]
    """<p>A list of associated error information, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAssociateProjectAssetsResponse:
    out: BatchAssociateProjectAssetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("errors") is not None:
        import capo_iotsitewise.types.batch_associate_project_assets_errors

        out["errors"] = (
            capo_iotsitewise.types.batch_associate_project_assets_errors._deserialize_json(
                data["errors"]
            )
        )
    return out
