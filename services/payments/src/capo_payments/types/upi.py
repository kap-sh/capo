"""Generated from Smithy shape ``com.amazonaws.payments#Upi``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.display_label


class Upi(TypedDict, closed=True):
    app_name: NotRequired["capo_payments.types.display_label.DisplayLabel"]
    """<p>The name of the UPI app that the instrument is registered with.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: Upi) -> dict:
    out: dict = {}
    if "app_name" in value:
        out["appName"] = value["app_name"]
    return out


def deserialize_aws_json_1_0(data: dict) -> Upi:
    out: Upi = {}  # type: ignore[typeddict-item]
    if data.get("appName") is not None:
        out["app_name"] = data["appName"]
    return out
