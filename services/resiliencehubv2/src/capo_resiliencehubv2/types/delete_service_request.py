"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteServiceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn


class DeleteServiceRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteServiceRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    return out
