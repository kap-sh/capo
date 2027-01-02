"""Generated from Smithy shape ``com.amazonaws.inspector2#DescribeOrganizationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.auto_enable


class DescribeOrganizationConfigurationResponse(TypedDict, closed=True):
    auto_enable: NotRequired["capo_inspector2.types.auto_enable.AutoEnable"]
    """<p>The scan types are automatically enabled for new members of your organization.</p>"""
    max_account_limit_reached: NotRequired["bool"]
    """<p>Represents whether your organization has reached the maximum Amazon Web Services account limit for Amazon Inspector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeOrganizationConfigurationResponse:
    out: DescribeOrganizationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("autoEnable") is not None:
        import capo_inspector2.types.auto_enable

        out["auto_enable"] = capo_inspector2.types.auto_enable._deserialize_json(
            data["autoEnable"]
        )
    if data.get("maxAccountLimitReached") is not None:
        out["max_account_limit_reached"] = data["maxAccountLimitReached"]
    return out
