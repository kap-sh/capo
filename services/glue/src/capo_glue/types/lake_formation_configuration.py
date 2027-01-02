"""Generated from Smithy shape ``com.amazonaws.glue#LakeFormationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.account_id
    import capo_glue.types.nullable_boolean


class LakeFormationConfiguration(TypedDict, closed=True):
    use_lake_formation_credentials: NotRequired[
        "capo_glue.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Specifies whether to use Lake Formation credentials for the crawler instead of the IAM role credentials.</p>"""
    account_id: NotRequired["capo_glue.types.account_id.AccountId"]
    """<p>Required for cross account crawls. For same account crawls as the target data, this can be left as null.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LakeFormationConfiguration) -> dict:
    out: dict = {}
    if "use_lake_formation_credentials" in value:
        out["UseLakeFormationCredentials"] = value["use_lake_formation_credentials"]
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> LakeFormationConfiguration:
    out: LakeFormationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("UseLakeFormationCredentials") is not None:
        out["use_lake_formation_credentials"] = data["UseLakeFormationCredentials"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    return out
