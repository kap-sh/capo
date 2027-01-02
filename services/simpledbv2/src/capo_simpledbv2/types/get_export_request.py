"""Generated from Smithy shape ``com.amazonaws.simpledbv2#GetExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_simpledbv2.types.export_arn


class GetExportRequest(TypedDict, closed=True):
    export_arn: "capo_simpledbv2.types.export_arn.ExportArn"
    """Unique ARN identifier of the export."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetExportRequest) -> dict:
    out: dict = {}
    out["exportArn"] = value["export_arn"]
    return out
