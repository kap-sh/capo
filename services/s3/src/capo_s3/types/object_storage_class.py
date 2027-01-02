"""Generated from Smithy shape ``com.amazonaws.s3#ObjectStorageClass``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element

ObjectStorageClass: TypeAlias = Literal[
    "STANDARD",
    "REDUCED_REDUNDANCY",
    "GLACIER",
    "STANDARD_IA",
    "ONEZONE_IA",
    "INTELLIGENT_TIERING",
    "DEEP_ARCHIVE",
    "OUTPOSTS",
    "GLACIER_IR",
    "SNOW",
    "EXPRESS_ONEZONE",
    "FSX_OPENZFS",
    "FSX_ONTAP",
    "AWS_BACKUP_WARM",
    "AWS_BACKUP_LOW_COST_WARM",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> ObjectStorageClass:
    return cast(ObjectStorageClass, text)


def _deserialize_xml(el: Element) -> ObjectStorageClass:
    return _from_xml_text(el.text or "")
