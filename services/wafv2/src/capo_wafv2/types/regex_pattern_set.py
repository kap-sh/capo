"""Generated from Smithy shape ``com.amazonaws.wafv2#RegexPatternSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.entity_description
    import capo_wafv2.types.entity_id
    import capo_wafv2.types.entity_name
    import capo_wafv2.types.regular_expression_list
    import capo_wafv2.types.resource_arn


class RegexPatternSet(TypedDict, closed=True):
    name: NotRequired["capo_wafv2.types.entity_name.EntityName"]
    """<p>The name of the set. You cannot change the name after you create the set.</p>"""
    id: NotRequired["capo_wafv2.types.entity_id.EntityId"]
    """<p>A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete.</p>"""
    arn: NotRequired["capo_wafv2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the entity.</p>"""
    description: NotRequired["capo_wafv2.types.entity_description.EntityDescription"]
    """<p>A description of the set that helps with identification. </p>"""
    regular_expression_list: NotRequired[
        "capo_wafv2.types.regular_expression_list.RegularExpressionList"
    ]
    """<p>The regular expression patterns in the set.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegexPatternSet:
    out: RegexPatternSet = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RegularExpressionList") is not None:
        import capo_wafv2.types.regular_expression_list

        out["regular_expression_list"] = (
            capo_wafv2.types.regular_expression_list._deserialize_aws_json_1_1(
                data["RegularExpressionList"]
            )
        )
    return out
