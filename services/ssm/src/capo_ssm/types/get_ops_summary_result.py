"""Generated from Smithy shape ``com.amazonaws.ssm#GetOpsSummaryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.ops_entity_list


class GetOpsSummaryResult(TypedDict, closed=True):
    entities: NotRequired["capo_ssm.types.ops_entity_list.OpsEntityList"]
    """<p>The list of aggregated details and filtered OpsData.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetOpsSummaryResult:
    out: GetOpsSummaryResult = {}  # type: ignore[typeddict-item]
    if data.get("Entities") is not None:
        import capo_ssm.types.ops_entity_list

        out["entities"] = capo_ssm.types.ops_entity_list._deserialize_aws_json_1_1(
            data["Entities"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
