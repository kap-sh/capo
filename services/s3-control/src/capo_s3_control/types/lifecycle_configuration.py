"""Generated from Smithy shape ``com.amazonaws.s3control#LifecycleConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.lifecycle_rules


class LifecycleConfiguration(TypedDict, closed=True):
    rules: NotRequired["capo_s3_control.types.lifecycle_rules.LifecycleRules"]
    """<p>A lifecycle rule for individual objects in an Outposts bucket. </p>"""


# --- restXml ser/de ---
def _serialize_xml(value: LifecycleConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "rules" in value:
        import capo_s3_control.types.lifecycle_rules

        capo_s3_control.types.lifecycle_rules._serialize_xml(
            value["rules"], el, "Rules"
        )
