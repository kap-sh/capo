"""Generated from Smithy shape ``com.amazonaws.codebuild#InvalidateProjectCacheInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class InvalidateProjectCacheInput(TypedDict, closed=True):
    project_name: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>The name of the CodeBuild build project that the cache is reset for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InvalidateProjectCacheInput) -> dict:
    out: dict = {}
    out["projectName"] = value["project_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InvalidateProjectCacheInput) -> dict:
    out: dict = {}
    out["projectName"] = value["project_name"]
    return out
