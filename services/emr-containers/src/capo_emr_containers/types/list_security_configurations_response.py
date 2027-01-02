"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListSecurityConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.next_token
    import capo_emr_containers.types.security_configurations


class ListSecurityConfigurationsResponse(TypedDict, closed=True):
    security_configurations: NotRequired[
        "capo_emr_containers.types.security_configurations.SecurityConfigurations"
    ]
    """<p>The list of returned security configurations.</p>"""
    next_token: NotRequired["capo_emr_containers.types.next_token.NextToken"]
    """<p>The token for the next set of security configurations to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityConfigurationsResponse:
    out: ListSecurityConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityConfigurations") is not None:
        import capo_emr_containers.types.security_configurations

        out["security_configurations"] = (
            capo_emr_containers.types.security_configurations._deserialize_json(
                data["securityConfigurations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
