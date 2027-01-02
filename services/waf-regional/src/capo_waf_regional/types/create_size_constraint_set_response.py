"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateSizeConstraintSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.size_constraint_set


class CreateSizeConstraintSetResponse(TypedDict, closed=True):
    size_constraint_set: NotRequired[
        "capo_waf_regional.types.size_constraint_set.SizeConstraintSet"
    ]
    """<p>A <a>SizeConstraintSet</a> that contains no <code>SizeConstraint</code> objects.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateSizeConstraintSet</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSizeConstraintSetResponse:
    out: CreateSizeConstraintSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("SizeConstraintSet") is not None:
        import capo_waf_regional.types.size_constraint_set

        out["size_constraint_set"] = (
            capo_waf_regional.types.size_constraint_set._deserialize_aws_json_1_1(
                data["SizeConstraintSet"]
            )
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
