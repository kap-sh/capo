"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListByoipCidrsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.byoip_cidrs
    import capo_global_accelerator.types.generic_string


class ListByoipCidrsResponse(TypedDict, closed=True):
    byoip_cidrs: NotRequired["capo_global_accelerator.types.byoip_cidrs.ByoipCidrs"]
    """<p>Information about your address ranges.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListByoipCidrsResponse:
    out: ListByoipCidrsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ByoipCidrs") is not None:
        import capo_global_accelerator.types.byoip_cidrs

        out["byoip_cidrs"] = (
            capo_global_accelerator.types.byoip_cidrs._deserialize_aws_json_1_1(
                data["ByoipCidrs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
