"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeleteTypePolicyOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class DeleteTypePolicyOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteTypePolicyOutput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pass


def deserialize_query(el: Element) -> DeleteTypePolicyOutput:
    out: DeleteTypePolicyOutput = {}  # type: ignore[typeddict-item]
    return out
