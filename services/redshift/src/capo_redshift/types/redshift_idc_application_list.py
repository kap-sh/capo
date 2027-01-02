"""Generated from Smithy shape ``com.amazonaws.redshift#RedshiftIdcApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.redshift_idc_application

RedshiftIdcApplicationList: TypeAlias = list[
    "capo_redshift.types.redshift_idc_application.RedshiftIdcApplication"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RedshiftIdcApplicationList:
    import capo_redshift.types.redshift_idc_application

    out: RedshiftIdcApplicationList = []
    for child in el.findall("member"):
        out.append(
            capo_redshift.types.redshift_idc_application._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RedshiftIdcApplicationList:
    import capo_redshift.types.redshift_idc_application

    out: RedshiftIdcApplicationList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.redshift_idc_application._deserialize_query(child)
        )
    return out
