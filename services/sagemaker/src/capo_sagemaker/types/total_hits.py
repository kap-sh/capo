"""Generated from Smithy shape ``com.amazonaws.sagemaker#TotalHits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.long
    import capo_sagemaker.types.relation


class TotalHits(TypedDict, closed=True):
    value: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The total number of matching results. This value may be exact or an estimate, depending on the <code>Relation</code> field.</p>"""
    relation: NotRequired["capo_sagemaker.types.relation.Relation"]
    """<p>Indicates the relationship between the returned <code>Value</code> and the actual total number of matching results. Possible values are:</p> <ul> <li> <p> <code>EqualTo</code>: The <code>Value</code> is the exact count of matching results.</p> </li> <li> <p> <code>GreaterThanOrEqualTo</code>: The <code>Value</code> is a lower bound of the actual count of matching results.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TotalHits:
    out: TotalHits = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Relation") is not None:
        import capo_sagemaker.types.relation

        out["relation"] = capo_sagemaker.types.relation._deserialize_aws_json_1_1(
            data["Relation"]
        )
    return out
