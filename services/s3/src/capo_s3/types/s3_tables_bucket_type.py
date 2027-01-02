"""Generated from Smithy shape ``com.amazonaws.s3#S3TablesBucketType``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element

S3TablesBucketType: TypeAlias = Literal[
    "aws",
    "customer",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> S3TablesBucketType:
    return cast(S3TablesBucketType, text)


def _deserialize_xml(el: Element) -> S3TablesBucketType:
    return _from_xml_text(el.text or "")
