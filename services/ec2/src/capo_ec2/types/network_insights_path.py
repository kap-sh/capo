"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInsightsPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.ip_address
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.network_insights_path_id
    import capo_ec2.types.path_filter
    import capo_ec2.types.protocol
    import capo_ec2.types.resource_arn
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class NetworkInsightsPath(TypedDict, closed=True):
    network_insights_path_id: NotRequired[
        "capo_ec2.types.network_insights_path_id.NetworkInsightsPathId"
    ]
    """<p>The ID of the path.</p>"""
    network_insights_path_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the path.</p>"""
    created_date: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The time stamp when the path was created.</p>"""
    source: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the source.</p>"""
    destination: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the destination.</p>"""
    source_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the source.</p>"""
    destination_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the destination.</p>"""
    source_ip: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The IP address of the source.</p>"""
    destination_ip: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The IP address of the destination.</p>"""
    protocol: NotRequired["capo_ec2.types.protocol.Protocol"]
    """<p>The protocol.</p>"""
    destination_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The destination port.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags associated with the path.</p>"""
    filter_at_source: NotRequired["capo_ec2.types.path_filter.PathFilter"]
    """<p>Scopes the analysis to network paths that match specific filters at the source.</p>"""
    filter_at_destination: NotRequired["capo_ec2.types.path_filter.PathFilter"]
    """<p>Scopes the analysis to network paths that match specific filters at the destination.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInsightsPath:
    out: NetworkInsightsPath = {}  # type: ignore[typeddict-item]
    child_network_insights_path_id = el.find("networkInsightsPathId")
    if child_network_insights_path_id is not None:
        out["network_insights_path_id"] = str(child_network_insights_path_id.text or "")
    child_network_insights_path_arn = el.find("networkInsightsPathArn")
    if child_network_insights_path_arn is not None:
        out["network_insights_path_arn"] = str(
            child_network_insights_path_arn.text or ""
        )
    child_created_date = el.find("createdDate")
    if child_created_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["created_date"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_created_date
            )
        )
    child_source = el.find("source")
    if child_source is not None:
        out["source"] = str(child_source.text or "")
    child_destination = el.find("destination")
    if child_destination is not None:
        out["destination"] = str(child_destination.text or "")
    child_source_arn = el.find("sourceArn")
    if child_source_arn is not None:
        out["source_arn"] = str(child_source_arn.text or "")
    child_destination_arn = el.find("destinationArn")
    if child_destination_arn is not None:
        out["destination_arn"] = str(child_destination_arn.text or "")
    child_source_ip = el.find("sourceIp")
    if child_source_ip is not None:
        out["source_ip"] = str(child_source_ip.text or "")
    child_destination_ip = el.find("destinationIp")
    if child_destination_ip is not None:
        out["destination_ip"] = str(child_destination_ip.text or "")
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        import capo_ec2.types.protocol

        out["protocol"] = capo_ec2.types.protocol._deserialize_ec2_query(child_protocol)
    child_destination_port = el.find("destinationPort")
    if child_destination_port is not None:
        out["destination_port"] = int(child_destination_port.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_filter_at_source = el.find("filterAtSource")
    if child_filter_at_source is not None:
        import capo_ec2.types.path_filter

        out["filter_at_source"] = capo_ec2.types.path_filter._deserialize_ec2_query(
            child_filter_at_source
        )
    child_filter_at_destination = el.find("filterAtDestination")
    if child_filter_at_destination is not None:
        import capo_ec2.types.path_filter

        out["filter_at_destination"] = (
            capo_ec2.types.path_filter._deserialize_ec2_query(
                child_filter_at_destination
            )
        )
    return out
