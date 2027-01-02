"""Generated from Smithy shape ``com.amazonaws.s3control#ObjectLambdaAccessPointAliasStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element

ObjectLambdaAccessPointAliasStatus: TypeAlias = Literal[
    "PROVISIONING",
    "READY",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> ObjectLambdaAccessPointAliasStatus:
    return cast(ObjectLambdaAccessPointAliasStatus, text)


def _deserialize_xml(el: Element) -> ObjectLambdaAccessPointAliasStatus:
    return _from_xml_text(el.text or "")
