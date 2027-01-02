"""Generated from Smithy shape ``com.amazonaws.s3control#GetBucketLifecycleConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.lifecycle_rules


class GetBucketLifecycleConfigurationResult(TypedDict, closed=True):
    rules: NotRequired["capo_s3_control.types.lifecycle_rules.LifecycleRules"]
    """<p>Container for the lifecycle rule of the Outposts bucket.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketLifecycleConfigurationResult:
    out: GetBucketLifecycleConfigurationResult = {}  # type: ignore[typeddict-item]
    child_rules = el.find("Rules")
    if child_rules is not None:
        import capo_s3_control.types.lifecycle_rules

        out["rules"] = capo_s3_control.types.lifecycle_rules._deserialize_xml(
            child_rules
        )
    return out
