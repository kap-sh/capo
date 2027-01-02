"""Generated from Smithy shape ``com.amazonaws.autoscaling#DetachTrafficSourcesType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.traffic_sources
    import capo_auto_scaling.types.xml_string_max_len255


class DetachTrafficSourcesType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    traffic_sources: NotRequired[
        "capo_auto_scaling.types.traffic_sources.TrafficSources"
    ]
    """<p>The unique identifiers of one or more traffic sources. You can specify up to 10 traffic sources.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DetachTrafficSourcesType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "traffic_sources" in value:
        import capo_auto_scaling.types.traffic_sources

        capo_auto_scaling.types.traffic_sources._serialize_query(
            value["traffic_sources"], pairs, f"{key_prefix}TrafficSources"
        )
