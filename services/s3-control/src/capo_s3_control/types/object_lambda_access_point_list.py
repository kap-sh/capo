"""Generated from Smithy shape ``com.amazonaws.s3control#ObjectLambdaAccessPointList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.object_lambda_access_point

ObjectLambdaAccessPointList: TypeAlias = list[
    "capo_s3_control.types.object_lambda_access_point.ObjectLambdaAccessPoint"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ObjectLambdaAccessPointList:
    import capo_s3_control.types.object_lambda_access_point

    out: ObjectLambdaAccessPointList = []
    for child in el.findall("ObjectLambdaAccessPoint"):
        out.append(
            capo_s3_control.types.object_lambda_access_point._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ObjectLambdaAccessPointList:
    import capo_s3_control.types.object_lambda_access_point

    out: ObjectLambdaAccessPointList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.object_lambda_access_point._deserialize_xml(child)
        )
    return out
