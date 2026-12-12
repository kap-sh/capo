"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#PutBusinessPlanSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.aws_engagement
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token


class PutBusinessPlanSettingsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog to update the settings for. The setting applies only to this catalog. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    allow_aws_engagement: NotRequired[
        "capo_partnercentral_account.types.aws_engagement.AwsEngagement"
    ]
    """<p>Specifies whether you allow AWS to make changes to your business plans in the catalog. If you don't provide a value, the current value doesn't change.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_account.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PutBusinessPlanSettingsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "allow_aws_engagement" in value:
        import capo_partnercentral_account.types.aws_engagement

        out["AllowAwsEngagement"] = (
            capo_partnercentral_account.types.aws_engagement.serialize_aws_json_1_0(
                value["allow_aws_engagement"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> PutBusinessPlanSettingsRequest:
    out: PutBusinessPlanSettingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("AllowAwsEngagement") is not None:
        import capo_partnercentral_account.types.aws_engagement

        out["allow_aws_engagement"] = (
            capo_partnercentral_account.types.aws_engagement.deserialize_aws_json_1_0(
                data["AllowAwsEngagement"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
