"""Generated from Smithy shape ``com.amazonaws.mgn#StartImportRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.client_idempotency_token
    import capo_mgn.types.s3_bucket_source
    import capo_mgn.types.tags_map


class StartImportRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_mgn.types.client_idempotency_token.ClientIdempotencyToken"
    ]
    """<p>Start import request client token.</p>"""
    s3_bucket_source: "capo_mgn.types.s3_bucket_source.S3BucketSource"
    """<p>Start import request s3 bucket source.</p>"""
    tags: NotRequired["capo_mgn.types.tags_map.TagsMap"]
    """<p>Start import request tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartImportRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    import capo_mgn.types.s3_bucket_source

    out["s3BucketSource"] = capo_mgn.types.s3_bucket_source._serialize_json(
        value["s3_bucket_source"]
    )
    if "tags" in value:
        import capo_mgn.types.tags_map

        out["tags"] = capo_mgn.types.tags_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: StartImportRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
