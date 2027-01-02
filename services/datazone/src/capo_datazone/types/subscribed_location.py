"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.aws_account_id
    import capo_datazone.types.aws_region


class SubscribedLocation(TypedDict, closed=True):
    account_id: "capo_datazone.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account in which the subscription grant is fulfilled.</p>"""
    region: "capo_datazone.types.aws_region.AwsRegion"
    """<p>The Amazon Web Services Region in which the subscription grant is fulfilled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubscribedLocation) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    out["region"] = value["region"]
    return out


def _deserialize_json(data: dict) -> SubscribedLocation:
    out: SubscribedLocation = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    return out
