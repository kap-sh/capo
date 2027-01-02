"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeIamInstanceProfileAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.iam_instance_profile_association_set
    import capo_ec2.types.next_token


class DescribeIamInstanceProfileAssociationsResult(TypedDict, closed=True):
    iam_instance_profile_associations: NotRequired[
        "capo_ec2.types.iam_instance_profile_association_set.IamInstanceProfileAssociationSet"
    ]
    """<p>Information about the IAM instance profile associations.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeIamInstanceProfileAssociationsResult:
    out: DescribeIamInstanceProfileAssociationsResult = {}  # type: ignore[typeddict-item]
    child_iam_instance_profile_associations = el.find(
        "iamInstanceProfileAssociationSet"
    )
    if child_iam_instance_profile_associations is not None:
        import capo_ec2.types.iam_instance_profile_association_set

        out["iam_instance_profile_associations"] = (
            capo_ec2.types.iam_instance_profile_association_set._deserialize_ec2_query(
                child_iam_instance_profile_associations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
