"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListSecurityConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.date
    import capo_emr_containers.types.java_integer
    import capo_emr_containers.types.next_token


class ListSecurityConfigurationsRequest(TypedDict, closed=True):
    created_after: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>The date and time after which the security configuration was created.</p>"""
    created_before: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>The date and time before which the security configuration was created.</p>"""
    max_results: NotRequired["capo_emr_containers.types.java_integer.JavaInteger"]
    """<p>The maximum number of security configurations the operation can list.</p>"""
    next_token: NotRequired["capo_emr_containers.types.next_token.NextToken"]
    """<p>The token for the next set of security configurations to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSecurityConfigurationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSecurityConfigurationsRequest:
    out: ListSecurityConfigurationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("createdAfter") is not None:
        import capo_emr_containers.types.date

        out["created_after"] = capo_emr_containers.types.date.deserialize_json(
            data["createdAfter"]
        )
    if data.get("createdBefore") is not None:
        import capo_emr_containers.types.date

        out["created_before"] = capo_emr_containers.types.date.deserialize_json(
            data["createdBefore"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
