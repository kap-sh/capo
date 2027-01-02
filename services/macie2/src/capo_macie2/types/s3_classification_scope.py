"""Generated from Smithy shape ``com.amazonaws.macie2#S3ClassificationScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.s3_classification_scope_exclusion


class S3ClassificationScope(TypedDict, closed=True):
    excludes: NotRequired[
        "capo_macie2.types.s3_classification_scope_exclusion.S3ClassificationScopeExclusion"
    ]
    """<p>The S3 buckets that are excluded.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3ClassificationScope:
    out: S3ClassificationScope = {}  # type: ignore[typeddict-item]
    if data.get("excludes") is not None:
        import capo_macie2.types.s3_classification_scope_exclusion

        out["excludes"] = (
            capo_macie2.types.s3_classification_scope_exclusion._deserialize_json(
                data["excludes"]
            )
        )
    return out
