"""Generated from Smithy shape ``com.amazonaws.securitylake#LogSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.aws_account_id
    import capo_securitylake.types.log_source_resource_list
    import capo_securitylake.types.region


class LogSource(TypedDict, closed=True):
    account: NotRequired["capo_securitylake.types.aws_account_id.AwsAccountId"]
    """<p>Specify the account from which you want to collect logs.</p>"""
    region: NotRequired["capo_securitylake.types.region.Region"]
    """<p>Specify the Regions from which you want to collect logs.</p>"""
    sources: NotRequired[
        "capo_securitylake.types.log_source_resource_list.LogSourceResourceList"
    ]
    """<p>Specify the sources from which you want to collect logs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogSource:
    out: LogSource = {}  # type: ignore[typeddict-item]
    if data.get("account") is not None:
        out["account"] = data["account"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("sources") is not None:
        import capo_securitylake.types.log_source_resource_list

        out["sources"] = (
            capo_securitylake.types.log_source_resource_list._deserialize_json(
                data["sources"]
            )
        )
    return out
