"""Generated from Smithy shape ``com.amazonaws.codebuild#ListSourceCredentialsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.source_credentials_infos


class ListSourceCredentialsOutput(TypedDict, closed=True):
    source_credentials_infos: NotRequired[
        "capo_codebuild.types.source_credentials_infos.SourceCredentialsInfos"
    ]
    """<p> A list of <code>SourceCredentialsInfo</code> objects. Each <code>SourceCredentialsInfo</code> object includes the authentication type, token ARN, and type of source provider for one set of credentials. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSourceCredentialsOutput:
    out: ListSourceCredentialsOutput = {}  # type: ignore[typeddict-item]
    if data.get("sourceCredentialsInfos") is not None:
        import capo_codebuild.types.source_credentials_infos

        out["source_credentials_infos"] = (
            capo_codebuild.types.source_credentials_infos._deserialize_aws_json_1_1(
                data["sourceCredentialsInfos"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListSourceCredentialsOutput:
    out: ListSourceCredentialsOutput = {}  # type: ignore[typeddict-item]
    if data.get("sourceCredentialsInfos") is not None:
        import capo_codebuild.types.source_credentials_infos

        out["source_credentials_infos"] = (
            capo_codebuild.types.source_credentials_infos._deserialize_cbor(
                data["sourceCredentialsInfos"]
            )
        )
    return out
