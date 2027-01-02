"""Generated from Smithy shape ``com.amazonaws.drs#DescribeLaunchConfigurationTemplatesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_configuration_templates
    import capo_drs.types.pagination_token


class DescribeLaunchConfigurationTemplatesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_drs.types.launch_configuration_templates.LaunchConfigurationTemplates"
    ]
    """<p>List of items returned by DescribeLaunchConfigurationTemplates.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Launch Configuration Template to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeLaunchConfigurationTemplatesResponse:
    out: DescribeLaunchConfigurationTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_drs.types.launch_configuration_templates

        out["items"] = capo_drs.types.launch_configuration_templates._deserialize_json(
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
        import capo_drs.types.launch_configuration_templates

        out["items"] = capo_drs.types.launch_configuration_templates._redact_sensitive(
            value["items"]
        )
    return out
