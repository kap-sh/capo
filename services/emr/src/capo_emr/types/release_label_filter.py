"""Generated from Smithy shape ``com.amazonaws.emr#ReleaseLabelFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string


class ReleaseLabelFilter(TypedDict, closed=True):
    prefix: NotRequired["capo_emr.types.string.String"]
    """<p>Optional release label version prefix filter. For example, <code>emr-5</code>.</p>"""
    application: NotRequired["capo_emr.types.string.String"]
    """<p>Optional release label application filter. For example, <code>spark@2.1.0</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReleaseLabelFilter) -> dict:
    out: dict = {}
    if "prefix" in value:
        out["Prefix"] = value["prefix"]
    if "application" in value:
        out["Application"] = value["application"]
    return out
