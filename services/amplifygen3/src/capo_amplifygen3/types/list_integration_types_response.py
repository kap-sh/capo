"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListIntegrationTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_type_list
    import capo_amplifygen3.types.next_token


class ListIntegrationTypesResponse(TypedDict, closed=True):
    integration_types: (
        "capo_amplifygen3.types.integration_type_list.IntegrationTypeList"
    )
    """<p>The available integration types.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>A pagination token to retrieve the next page of results. Absent on the last page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntegrationTypesResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.integration_type_list

    out["IntegrationTypes"] = (
        capo_amplifygen3.types.integration_type_list.serialize_json(
            value["integration_types"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListIntegrationTypesResponse:
    out: ListIntegrationTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationTypes") is not None:
        import capo_amplifygen3.types.integration_type_list

        out["integration_types"] = (
            capo_amplifygen3.types.integration_type_list.deserialize_json(
                data["IntegrationTypes"]
            )
        )
    else:
        out["integration_types"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
