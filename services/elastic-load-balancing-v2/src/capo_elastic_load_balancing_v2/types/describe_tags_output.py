"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.tag_descriptions


class DescribeTagsOutput(TypedDict, closed=True):
    tag_descriptions: NotRequired[
        "capo_elastic_load_balancing_v2.types.tag_descriptions.TagDescriptions"
    ]
    """<p>Information about the tags.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeTagsOutput:
    out: DescribeTagsOutput = {}  # type: ignore[typeddict-item]
    child_tag_descriptions = el.find("TagDescriptions")
    if child_tag_descriptions is not None:
        import capo_elastic_load_balancing_v2.types.tag_descriptions

        out["tag_descriptions"] = (
            capo_elastic_load_balancing_v2.types.tag_descriptions._deserialize_query(
                child_tag_descriptions
            )
        )
    return out
