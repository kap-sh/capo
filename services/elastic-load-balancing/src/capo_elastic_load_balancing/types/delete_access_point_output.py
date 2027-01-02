"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DeleteAccessPointOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class DeleteAccessPointOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteAccessPointOutput:
    out: DeleteAccessPointOutput = {}  # type: ignore[typeddict-item]
    return out
