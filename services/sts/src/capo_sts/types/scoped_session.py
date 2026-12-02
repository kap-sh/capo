"""Generated from Smithy shape ``com.amazonaws.sts#ScopedSession``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.arn_type
    import capo_sts.types.scoped_session_id_type


class ScopedSession(TypedDict, closed=True):
    scoped_session_id: "capo_sts.types.scoped_session_id_type.scopedSessionIdType"
    """<p>A unique identifier for the scoped session. Because the identity is preserved, this identifies the same principal as the calling session.</p>"""
    arn: "capo_sts.types.arn_type.arnType"
    """<p>The ARN of the scoped session. For more information about ARNs and how to use them in policies, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html">IAM Identifiers</a> in the <i>IAM User Guide</i>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: ScopedSession, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ScopedSessionId", str(value["scoped_session_id"])))
    pairs.append((f"{key_prefix}Arn", str(value["arn"])))


def deserialize_query(el: Element) -> ScopedSession:
    out: ScopedSession = {}  # type: ignore[typeddict-item]
    child_scoped_session_id = el.find("ScopedSessionId")
    if child_scoped_session_id is not None:
        out["scoped_session_id"] = str(child_scoped_session_id.text or "")
    else:
        out["scoped_session_id"] = ""
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    else:
        out["arn"] = ""
    return out
