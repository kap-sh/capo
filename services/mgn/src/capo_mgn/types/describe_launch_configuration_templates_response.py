"""Generated from Smithy shape ``com.amazonaws.mgn#DescribeLaunchConfigurationTemplatesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.launch_configuration_templates
    import capo_mgn.types.pagination_token


class DescribeLaunchConfigurationTemplatesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mgn.types.launch_configuration_templates.LaunchConfigurationTemplates"
    ]
    """<p>List of items returned by DescribeLaunchConfigurationTemplates.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>Next pagination token returned from DescribeLaunchConfigurationTemplates.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeLaunchConfigurationTemplatesResponse:
    out: DescribeLaunchConfigurationTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.launch_configuration_templates

        out["items"] = capo_mgn.types.launch_configuration_templates._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(
    value: DescribeLaunchConfigurationTemplatesResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_mgn.types.launch_configuration_templates

        out["items"] = capo_mgn.types.launch_configuration_templates._redact_sensitive(
            value["items"]
        )
    return out
