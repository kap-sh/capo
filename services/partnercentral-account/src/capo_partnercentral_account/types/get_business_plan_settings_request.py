"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetBusinessPlanSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.catalog


class GetBusinessPlanSettingsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog to get the settings for. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetBusinessPlanSettingsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetBusinessPlanSettingsRequest:
    out: GetBusinessPlanSettingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    return out
