"""Generated from Smithy shape ``com.amazonaws.s3#IntelligentTieringConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.intelligent_tiering_configuration

IntelligentTieringConfigurationList: TypeAlias = list[
    "capo_s3.types.intelligent_tiering_configuration.IntelligentTieringConfiguration"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> IntelligentTieringConfigurationList:
    import capo_s3.types.intelligent_tiering_configuration

    out: IntelligentTieringConfigurationList = []
    for child in el.findall("member"):
        out.append(
            capo_s3.types.intelligent_tiering_configuration._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> IntelligentTieringConfigurationList:
    import capo_s3.types.intelligent_tiering_configuration

    out: IntelligentTieringConfigurationList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3.types.intelligent_tiering_configuration._deserialize_xml(child)
        )
    return out
