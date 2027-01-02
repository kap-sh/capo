"""Generated from Smithy shape ``com.amazonaws.wafregional#GetSizeConstraintSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.size_constraint_set


class GetSizeConstraintSetResponse(TypedDict, closed=True):
    size_constraint_set: NotRequired[
        "capo_waf_regional.types.size_constraint_set.SizeConstraintSet"
    ]
    """<p>Information about the <a>SizeConstraintSet</a> that you specified in the <code>GetSizeConstraintSet</code> request. For more information, see the following topics:</p> <ul> <li> <p> <a>SizeConstraintSet</a>: Contains <code>SizeConstraintSetId</code>, <code>SizeConstraints</code>, and <code>Name</code> </p> </li> <li> <p> <code>SizeConstraints</code>: Contains an array of <a>SizeConstraint</a> objects. Each <code>SizeConstraint</code> object contains <a>FieldToMatch</a>, <code>TextTransformation</code>, <code>ComparisonOperator</code>, and <code>Size</code> </p> </li> <li> <p> <a>FieldToMatch</a>: Contains <code>Data</code> and <code>Type</code> </p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSizeConstraintSetResponse:
    out: GetSizeConstraintSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("SizeConstraintSet") is not None:
        import capo_waf_regional.types.size_constraint_set

        out["size_constraint_set"] = (
            capo_waf_regional.types.size_constraint_set._deserialize_aws_json_1_1(
                data["SizeConstraintSet"]
            )
        )
    return out
