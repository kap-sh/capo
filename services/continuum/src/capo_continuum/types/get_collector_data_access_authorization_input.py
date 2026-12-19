"""Generated from Smithy shape ``com.amazonaws.continuum#GetCollectorDataAccessAuthorizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.aws_account_id
    import capo_continuum.types.collector_id
    import capo_continuum.types.environment_arn


class GetCollectorDataAccessAuthorizationInput(TypedDict, closed=True):
    account_id: "capo_continuum.types.aws_account_id.AwsAccountId"
    """<p>The identifier of the account.</p>"""
    collector_id: "capo_continuum.types.collector_id.CollectorId"
    """<p>The identifier of the collector.</p>"""
    environment_arn: NotRequired["capo_continuum.types.environment_arn.EnvironmentArn"]
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCollectorDataAccessAuthorizationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCollectorDataAccessAuthorizationInput:
    out: GetCollectorDataAccessAuthorizationInput = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("collectorId") is not None:
        out["collector_id"] = data["collectorId"]
    else:
        out["collector_id"] = ""
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    return out
