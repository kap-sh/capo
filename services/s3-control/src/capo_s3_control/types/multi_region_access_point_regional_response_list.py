"""Generated from Smithy shape ``com.amazonaws.s3control#MultiRegionAccessPointRegionalResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.multi_region_access_point_regional_response

MultiRegionAccessPointRegionalResponseList: TypeAlias = list[
    "capo_s3_control.types.multi_region_access_point_regional_response.MultiRegionAccessPointRegionalResponse"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> MultiRegionAccessPointRegionalResponseList:
    import capo_s3_control.types.multi_region_access_point_regional_response

    out: MultiRegionAccessPointRegionalResponseList = []
    for child in el.findall("Region"):
        out.append(
            capo_s3_control.types.multi_region_access_point_regional_response._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> MultiRegionAccessPointRegionalResponseList:
    import capo_s3_control.types.multi_region_access_point_regional_response

    out: MultiRegionAccessPointRegionalResponseList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.multi_region_access_point_regional_response._deserialize_xml(
                child
            )
        )
    return out
