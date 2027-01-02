"""Generated from Smithy shape ``com.amazonaws.wafregional#GetChangeTokenStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token_status


class GetChangeTokenStatusResponse(TypedDict, closed=True):
    change_token_status: NotRequired[
        "capo_waf_regional.types.change_token_status.ChangeTokenStatus"
    ]
    """<p>The status of the change token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetChangeTokenStatusResponse:
    out: GetChangeTokenStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeTokenStatus") is not None:
        import capo_waf_regional.types.change_token_status

        out["change_token_status"] = (
            capo_waf_regional.types.change_token_status._deserialize_aws_json_1_1(
                data["ChangeTokenStatus"]
            )
        )
    return out
