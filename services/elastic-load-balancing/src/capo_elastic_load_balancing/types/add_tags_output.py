"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AddTagsOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class AddTagsOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AddTagsOutput:
    out: AddTagsOutput = {}  # type: ignore[typeddict-item]
    return out
