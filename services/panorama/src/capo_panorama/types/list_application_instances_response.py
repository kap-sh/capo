"""Generated from Smithy shape ``com.amazonaws.panorama#ListApplicationInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instances
    import capo_panorama.types.next_token


class ListApplicationInstancesResponse(TypedDict, closed=True):
    application_instances: NotRequired[
        "capo_panorama.types.application_instances.ApplicationInstances"
    ]
    """<p>A list of application instances.</p>"""
    next_token: NotRequired["capo_panorama.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationInstancesResponse:
    out: ListApplicationInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInstances") is not None:
        import capo_panorama.types.application_instances

        out["application_instances"] = (
            capo_panorama.types.application_instances._deserialize_json(
                data["ApplicationInstances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
