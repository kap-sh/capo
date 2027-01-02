"""Generated from Smithy shape ``com.amazonaws.macie2#DescribeOrganizationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean


class DescribeOrganizationConfigurationResponse(TypedDict, closed=True):
    auto_enable: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether Amazon Macie is enabled automatically for accounts that are added to the organization.</p>"""
    max_account_limit_reached: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the maximum number of Amazon Macie member accounts are part of the organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeOrganizationConfigurationResponse:
    out: DescribeOrganizationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("autoEnable") is not None:
        out["auto_enable"] = data["autoEnable"]
    if data.get("maxAccountLimitReached") is not None:
        out["max_account_limit_reached"] = data["maxAccountLimitReached"]
    return out
