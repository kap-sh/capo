"""Generated from Smithy shape ``com.amazonaws.cloudformation#PutTypePolicyOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class PutTypePolicyOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: PutTypePolicyOutput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pass


def deserialize_query(el: Element) -> PutTypePolicyOutput:
    out: PutTypePolicyOutput = {}  # type: ignore[typeddict-item]
    return out
