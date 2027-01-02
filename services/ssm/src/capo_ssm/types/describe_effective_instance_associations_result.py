"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeEffectiveInstanceAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.instance_association_list
    import capo_ssm.types.next_token


class DescribeEffectiveInstanceAssociationsResult(TypedDict, closed=True):
    associations: NotRequired[
        "capo_ssm.types.instance_association_list.InstanceAssociationList"
    ]
    """<p>The associations for the requested managed node.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeEffectiveInstanceAssociationsResult:
    out: DescribeEffectiveInstanceAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_ssm.types.instance_association_list

        out["associations"] = (
            capo_ssm.types.instance_association_list._deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
