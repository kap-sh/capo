"""Generated from Smithy shape ``com.amazonaws.securityhub#GetSoftwareResourcesV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.software_resource_result_list


class GetSoftwareResourcesV2Response(TypedDict, closed=True):
    software_resources: NotRequired[
        "capo_securityhub.types.software_resource_result_list.SoftwareResourceResultList"
    ]
    """<p>An array of resources that contain the specified software package.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSoftwareResourcesV2Response:
    out: GetSoftwareResourcesV2Response = {}  # type: ignore[typeddict-item]
    if data.get("SoftwareResources") is not None:
        import capo_securityhub.types.software_resource_result_list

        out["software_resources"] = (
            capo_securityhub.types.software_resource_result_list._deserialize_json(
                data["SoftwareResources"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
