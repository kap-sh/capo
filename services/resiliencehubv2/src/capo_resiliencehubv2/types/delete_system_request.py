"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteSystemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn


class DeleteSystemRequest(TypedDict, closed=True):
    system_arn: "capo_resiliencehubv2.types.arn.Arn"


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSystemRequest) -> dict:
    out: dict = {}
    out["systemArn"] = value["system_arn"]
    return out
