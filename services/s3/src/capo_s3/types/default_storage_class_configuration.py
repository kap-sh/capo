"""Generated from Smithy shape ``com.amazonaws.s3#DefaultStorageClassConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.bucket_default_storage_class


class DefaultStorageClassConfiguration(TypedDict, closed=True):
    default_storage_class: (
        "capo_s3.types.bucket_default_storage_class.BucketDefaultStorageClass"
    )
    """<p>The default storage class of the general purpose bucket. Valid values are <code>STANDARD</code> and <code>INTELLIGENT_TIERING</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DefaultStorageClassConfiguration, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.bucket_default_storage_class

    capo_s3.types.bucket_default_storage_class._serialize_xml(
        value["default_storage_class"], el, "DefaultStorageClass"
    )


def _deserialize_xml(el: Element) -> DefaultStorageClassConfiguration:
    out: DefaultStorageClassConfiguration = {}  # type: ignore[typeddict-item]
    child_default_storage_class = el.find("DefaultStorageClass")
    if child_default_storage_class is not None:
        import capo_s3.types.bucket_default_storage_class

        out["default_storage_class"] = (
            capo_s3.types.bucket_default_storage_class._deserialize_xml(
                child_default_storage_class
            )
        )
    else:
        import typing

        out["default_storage_class"] = typing.cast(
            "capo_s3.types.bucket_default_storage_class.BucketDefaultStorageClass", ""
        )
    return out
