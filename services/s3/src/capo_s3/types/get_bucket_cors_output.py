"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketCorsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.cors_rules


class GetBucketCorsOutput(TypedDict, closed=True):
    cors_rules: NotRequired["capo_s3.types.cors_rules.CORSRules"]
    """<p>A set of origins and methods (cross-origin access that you want to allow). You can add up to 100 rules to the configuration.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketCorsOutput:
    out: GetBucketCorsOutput = {}  # type: ignore[typeddict-item]
    if el.find("CORSRule") is not None:
        import capo_s3.types.cors_rules

        out["cors_rules"] = capo_s3.types.cors_rules._deserialize_xml_flat(
            el, "CORSRule"
        )
    return out
