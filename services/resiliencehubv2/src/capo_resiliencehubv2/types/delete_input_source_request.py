"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteInputSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.input_source_id


class DeleteInputSourceRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    input_source_id: "capo_resiliencehubv2.types.input_source_id.InputSourceId"
    """<p>The identifier of the input source to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteInputSourceRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    out["inputSourceId"] = value["input_source_id"]
    return out
