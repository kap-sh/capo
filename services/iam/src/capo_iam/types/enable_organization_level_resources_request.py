"""Generated from Smithy shape ``com.amazonaws.iam#EnableOrganizationLevelResourcesRequest``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class EnableOrganizationLevelResourcesRequest(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: EnableOrganizationLevelResourcesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(el: Element) -> EnableOrganizationLevelResourcesRequest:
    out: EnableOrganizationLevelResourcesRequest = {}  # type: ignore[typeddict-item]
    return out
