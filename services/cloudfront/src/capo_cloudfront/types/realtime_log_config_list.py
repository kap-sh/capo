"""Generated from Smithy shape ``com.amazonaws.cloudfront#RealtimeLogConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.realtime_log_config

RealtimeLogConfigList: TypeAlias = list[
    "capo_cloudfront.types.realtime_log_config.RealtimeLogConfig"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> RealtimeLogConfigList:
    import capo_cloudfront.types.realtime_log_config

    out: RealtimeLogConfigList = []
    for child in el.findall("member"):
        out.append(capo_cloudfront.types.realtime_log_config._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> RealtimeLogConfigList:
    import capo_cloudfront.types.realtime_log_config

    out: RealtimeLogConfigList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.realtime_log_config._deserialize_xml(child))
    return out
