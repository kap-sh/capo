"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInsightsAccessScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.network_insights_access_scope_id
    import capo_ec2.types.resource_arn
    import capo_ec2.types.tag_list


class NetworkInsightsAccessScope(TypedDict, closed=True):
    network_insights_access_scope_id: NotRequired[
        "capo_ec2.types.network_insights_access_scope_id.NetworkInsightsAccessScopeId"
    ]
    """<p>The ID of the Network Access Scope.</p>"""
    network_insights_access_scope_arn: NotRequired[
        "capo_ec2.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Network Access Scope.</p>"""
    created_date: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The creation date.</p>"""
    updated_date: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The last updated date.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInsightsAccessScope:
    out: NetworkInsightsAccessScope = {}  # type: ignore[typeddict-item]
    child_network_insights_access_scope_id = el.find("networkInsightsAccessScopeId")
    if child_network_insights_access_scope_id is not None:
        out["network_insights_access_scope_id"] = str(
            child_network_insights_access_scope_id.text or ""
        )
    child_network_insights_access_scope_arn = el.find("networkInsightsAccessScopeArn")
    if child_network_insights_access_scope_arn is not None:
        out["network_insights_access_scope_arn"] = str(
            child_network_insights_access_scope_arn.text or ""
        )
    child_created_date = el.find("createdDate")
    if child_created_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["created_date"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_created_date
            )
        )
    child_updated_date = el.find("updatedDate")
    if child_updated_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["updated_date"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_updated_date
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
