"""Generated from Smithy shape ``com.amazonaws.cloudtrail#StopImportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.uuid


class StopImportRequest(TypedDict, closed=True):
    import_id: "capo_cloudtrail.types.uuid.UUID"
    """<p> The ID of the import. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopImportRequest) -> dict:
    out: dict = {}
    out["ImportId"] = value["import_id"]
    return out
