"""Generated from Smithy shape ``com.amazonaws.endusermessaging#BrandProfileAttributeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of the attribute. A TEXT attribute holds its value directly. Other types, such as images and documents, reference media that you upload, and the response returns a presigned URL for the media.</p>"""
BrandProfileAttributeType: TypeAlias = Literal[
    "TEXT",
    "IMAGE",
    "DOCUMENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BrandProfileAttributeType) -> str:
    return value


def _deserialize_json(data: str) -> BrandProfileAttributeType:
    return cast(BrandProfileAttributeType, data)
