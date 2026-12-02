"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketDefaultStorageClassOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.default_storage_class_configuration


class GetBucketDefaultStorageClassOutput(TypedDict, closed=True):
    default_storage_class_configuration: NotRequired[
        "capo_s3.types.default_storage_class_configuration.DefaultStorageClassConfiguration"
    ]
    """<p>The configuration that specifies the default storage class of the general purpose bucket.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: GetBucketDefaultStorageClassOutput, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "default_storage_class_configuration" in value:
        import capo_s3.types.default_storage_class_configuration

        capo_s3.types.default_storage_class_configuration.serialize_xml(
            value["default_storage_class_configuration"],
            el,
            "DefaultStorageClassConfiguration",
        )


def deserialize_xml(el: Element) -> GetBucketDefaultStorageClassOutput:
    out: GetBucketDefaultStorageClassOutput = {}  # type: ignore[typeddict-item]
    child_default_storage_class_configuration = el.find(
        "DefaultStorageClassConfiguration"
    )
    if child_default_storage_class_configuration is not None:
        import capo_s3.types.default_storage_class_configuration

        out["default_storage_class_configuration"] = (
            capo_s3.types.default_storage_class_configuration.deserialize_xml(
                child_default_storage_class_configuration
            )
        )
    return out
