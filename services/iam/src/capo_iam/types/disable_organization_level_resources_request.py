"""Generated from Smithy shape ``com.amazonaws.iam#DisableOrganizationLevelResourcesRequest``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class DisableOrganizationLevelResourcesRequest(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: DisableOrganizationLevelResourcesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(el: Element) -> DisableOrganizationLevelResourcesRequest:
    out: DisableOrganizationLevelResourcesRequest = {}  # type: ignore[typeddict-item]
    return out
